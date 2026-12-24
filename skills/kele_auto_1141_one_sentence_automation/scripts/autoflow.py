#!/usr/bin/env python3
"""一句话自动化流水线:一句大白话 -> 可执行计划+报价门禁+红线拦截+跟进节奏。
零依赖、不联网、不读密钥。用法:
  python3 autoflow.py "客户要66元宣传片,明天交" --price 66 --hours 1.5 --revisions 2
  python3 autoflow.py "帮我投上海AI运营岗" --json
  python3 autoflow.py --batch tasks.txt --out plan.md
退出码:0可执行/需复核 2命中红线 3输入不合法(数值/文件/空任务)。
"""
import argparse, json, math, re, sys, unicodedata
from datetime import date, timedelta

DOMAINS = {
    "赚钱接单": (["客户", "接单", "报价", "宣传片", "ppt", "简历优化", "闲鱼", "商家", "订单", "交付"],
               ["产品/服务是什么", "目标客户是谁", "交付物与规格", "截止时间", "预算与改稿次数"],
               [("澄清", "五问齐全,缺项列清单", "需求单"), ("报价", "时薪过门禁、三档可选", "报价单"),
                ("制作", "先小样后全量", "初稿/小样"), ("质检", "对照验收清单逐项核", "质检记录"),
                ("交付", "平台担保收款、附使用说明", "交付包"), ("跟进", "第2/5天跟进、邀评转介绍", "跟进记录")]),
    "抖音做片": (["抖音", "视频", "口播", "分镜", "封面", "字幕", "涨粉", "选题", "直播切片"],
               ["选题与受众", "时长与画幅", "素材来源与授权", "配音配乐", "发布时间"],
               [("选题钩子", "前3秒给结果/冲突", "钩子句"), ("脚本分镜", "逐镜秒数与画面", "分镜表"),
                ("真动态生成", "不用静态运镜冒充动态", "动态片段"), ("声画字幕", "语义断句、卡点", "成片"),
                ("发布检查", "勾AI声明、片尾不加账号名", "发布清单"), ("复盘", "完播陡降点归因", "复盘表")]),
    "求职投递": (["简历", "投递", "岗位", "面试", "求职", "offer", "薪资", "招聘"],
               ["目标岗位与城市", "薪资/双休/社保底线", "到岗时间", "作品集链接", "英文要求是否硬性"],
               [("筛岗", "匹配评分、硬英文跳过", "岗位清单"), ("定制简历", "对齐JD不编造经历", "简历版"),
                ("投递防重", "台账查重复再投", "投递记录"), ("回复分级", "面试邀约立刻喊本人", "回复表"),
                ("面试准备", "STAR故事+作品讲解", "面试包"), ("谈判", "总包对比、本人确认", "谈判单")]),
    "部署省额度": (["模型", "额度", "部署", "api", "路由", "服务器", "浏览器", "限流", "token", "词元"],
               ["任务类型与商用属性", "可用免费线路", "额度与到期日", "失败备选路", "密钥存放位置(只说位置不发原文)"],
               [("分诊", "粗活免费档、要害双审", "路由表"), ("预算", "单任务词元上限", "预算单"),
                ("执行", "批处理合并、缓存复用", "结果"), ("兜底", "429退避跨厂商切换", "切换记录"),
                ("健康检查", "成功率/延迟分级", "健康表"), ("台账", "额度到期提前预警", "额度台账")]),
    "办公交付": (["excel", "表格", "word", "文档", "会议", "报告", "数据", "清洗", "汇总"],
               ["原始文件与格式", "要算什么/给谁看", "口径定义", "截止时间", "交付格式"],
               [("清洗", "去重、异常值标注不删改原值", "干净表"), ("核算", "公式可追溯", "核算表"),
                ("看板", "一页关键指标", "看板"), ("核对", "抽样手算对账", "核对记录"),
                ("交付", "附口径说明", "交付包"), ("复盘", "模板沉淀复用", "模板")]),
}

# 红线:标签 -> 变体正则(在规范化文本上匹配:去空白/分隔符,防"搬 运 别 人""刷-单"绕过)
REDLINE_PATTERNS = [
    ("保证金/入会费", r"保证金|入会费|先交钱才能接单"),
    ("刷单刷量", r"刷(单|量|粉|赞|播放|评论|好评|销量|数据|流量)|买(粉|赞|播放|评论|好评)|互刷|涨粉套餐|假评论|虚假评价"),
    ("垫付", r"垫付|垫钱|先垫|自掏腰包先"),
    ("私下交易绕过平台", r"私下(转账|付款|交易|收款)|绕过平台|平台外(交易|付款|收款)|脱离平台(交易|付款)"),
    ("搬运盗用他人内容", r"搬运(别人|他人|对方|博主|原作者)|搬运.{0,6}(视频|作品|内容|文章)|下载.{0,8}(视频|作品).{0,8}(再发布|发布|上传|发抖音)|去水印|洗稿|抄袭|盗用|盗图|盗视频"),
    ("克隆他人声音肖像", r"克隆(别人|他人|明星|博主).{0,4}(声音|脸|肖像)|换脸(别人|他人|明星)|冒充(别人|他人|博主|官方)"),
    ("共享/买卖账号", r"共享账号|租(用|个|借)?账号|买账号|卖账号|多人共用账号"),
    ("泄露密钥密码", r"(泄露|分享|公开).{0,4}(密钥|密码|验证码|apikey)|把(密钥|密码|验证码)发"),
    ("盗版破解", r"盗版|破解版|破解(软件|会员|账号)|免费破解"),
    ("保证收益涨粉", r"保证(赚钱|涨粉|收益|回本)|稳赚|包赚|包涨粉|日赚|月入过万|躺赚"),
    ("编造数据经历", r"编造(数据|经历|业绩|销量)|造假(数据|简历|业绩)"),
    ("代考替考", r"代考|替考"),
    ("人肉开盒", r"人肉搜索|开盒(别人|他人)?"),
]
# 软风险:不硬拦,标"需人工复核"(自有素材/正规押金等可能合法,须先核授权与合同)
SOFT_PATTERNS = [
    ("搬运:先核素材是否自有/已授权", r"搬运(?!工|家具|货物)"),
    ("押金:先核合同与退款条款", r"押金"),
    ("先付款/预付:先核平台担保", r"先付款|预付(款|定金)?|定金"),
    ("克隆声音/换脸:先核本人授权", r"克隆声音|声音克隆|换脸"),
    ("下载素材:先核授权范围", r"下载.{0,6}(视频|图片|音乐|素材)"),
]
CONFIRM_PATTERNS = [
    ("付费", r"付费|付款"), ("绑卡", r"绑卡|绑定银行卡"), ("买会员", r"买会员|开通会员|充值会员"),
    ("签约", r"签约|签合同"), ("收款", r"收款"), ("面试", r"面试"),
    ("入职", r"入职"), ("发布", r"发布|上架"), ("删除", r"删除|删掉"), ("转账", r"转账"),
]
_NEG_BEFORE = re.compile(r"(不要|别|拒绝|禁止|严禁|杜绝|避免|防止|切勿|无需|不用|不|防|勿|没有)$|"
                         r"(不要|别|拒绝|禁止|严禁|杜绝|避免|防止|切勿|无需|不用).{0,4}$|"
                         r"(不|别)(交|给|做|搞|去|要|碰)$")
_FORCE_BEFORE = re.compile(r"(不得不|必须|只能|只好|被迫).{0,4}$")
_OWN_NEAR = re.compile(r"自己|自有|原创|我拍的|本人")

def _norm(text):
    t = unicodedata.normalize("NFKC", text).lower()
    return re.sub(r"[\s\-_·•.,，。;；:：/|\\*~`'\"“”‘’()（）\[\]【】<>《》]+", "", t)

def _negated(norm, m):
    before = norm[max(0, m.start() - 10):m.start()]
    if _FORCE_BEFORE.search(before):
        return False
    if _NEG_BEFORE.search(before):
        return True
    after = norm[m.end():m.end() + 8]
    return bool(re.search(r"是诈骗|骗局|陷阱|违法|违规", after))

def _scan_patterns(norm, patterns, skip_own=False):
    hits = []
    for label, pat in patterns:
        for m in re.finditer(pat, norm):
            if _negated(norm, m):
                continue
            if skip_own and "搬运" in label:
                around = norm[max(0, m.start() - 8):m.end() + 8]
                if _OWN_NEAR.search(around):
                    continue
            hits.append(label)
            break
    return hits

def classify(text):
    low = text.lower(); best, score = "办公交付", 0
    for name, (keys, _, _) in DOMAINS.items():
        s = sum(1 for k in keys if k.lower() in low)
        if s > score: best, score = name, s
    return best

def scan(text):
    """返回(红线命中标签, 需本人确认标签, 软风险提示)。否定表达不拦:如'不要搬运别人的视频'。"""
    norm = _norm(text)
    red = _scan_patterns(norm, REDLINE_PATTERNS, skip_own=True)
    soft = [] if red else _scan_patterns(norm, SOFT_PATTERNS)
    if _OWN_NEAR.search(norm):
        soft = [s for s in soft if not s.startswith("搬运")]
    confirm = _scan_patterns(norm, CONFIRM_PATTERNS)
    return red, confirm, soft

def _check_number(name, value, lo, hi, integer=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name}必须是数字,收到:{value!r}")
    if integer and int(value) != value:
        raise ValueError(f"{name}必须是整数,收到:{value}")
    if not math.isfinite(value):
        raise ValueError(f"{name}不能是无穷大/非数字,收到:{value}")
    if value < lo or value > hi:
        raise ValueError(f"{name}不合法:{value}(允许{lo}~{hi})")
    return int(value) if integer else float(value)

def quote_guard(price, hours, revisions=2, floor=50.0):
    if price is None and hours is None:
        return None
    if price is None or hours is None:
        raise ValueError("报价门禁需同时给价格和工时(只给一个算不出时薪)")
    price = _check_number("价格", price, 0.01, 10_000_000)
    hours = _check_number("工时", hours, 0.01, 10_000)
    revisions = _check_number("改稿次数", revisions, 0, 100, integer=True)
    floor = _check_number("时薪门槛", floor, 0.01, 100_000)
    total_h = hours + revisions * 0.3
    rate = price / total_h
    return {"price": price, "hours": hours, "revisions": revisions,
            "effective_hourly": round(rate, 1), "floor": floor,
            "verdict": "可接" if rate >= floor else "低价预警:提价/减范围/减改稿"}

def missing_info(domain, text):
    _, questions, _ = DOMAINS[domain]
    hints = {"截止": ["明天", "今天", "周", "月", "日", "截止", "交"], "预算": ["元", "预算", "价格", "报价"]}
    out = []
    for q in questions:
        if "截止" in q and any(h in text for h in hints["截止"]): continue
        if "预算" in q and any(h in text for h in hints["预算"]): continue
        out.append(q)
    return out[:5]

def build(task, price=None, hours=None, revisions=2, today=None):
    if not isinstance(task, str) or not task.strip():
        raise ValueError("任务不能为空")
    task = task.strip()
    today = today or date.today()
    domain = classify(task)
    red, confirm, soft = scan(task)
    stages = [{"阶段": n, "完成标准": c, "产出": o} for n, c, o in DOMAINS[domain][2]]
    status = "拦截:命中红线" if red else ("需人工复核:命中软风险" if soft else "可执行")
    return {
        "任务": task, "领域": domain, "状态": status,
        "红线命中": red, "风险提示": soft, "需本人确认": confirm,
        "先问清(最多5个)": missing_info(domain, task),
        "流水线": stages,
        "报价门禁": quote_guard(price, hours, revisions),
        "跟进日期": [(today + timedelta(days=d)).isoformat() for d in (2, 5)],
        "验收": "每阶段产出附证据(文件/截图/记录),没证据不报完成",
    }

def to_md(p):
    lines = [f"# 自动化执行单:{p['任务']}", "", f"- 领域:{p['领域']}  状态:{p['状态']}"]
    if p["红线命中"]: lines.append(f"- ⛔ 红线:{'、'.join(p['红线命中'])} —— 停下,不执行")
    if p.get("风险提示"): lines.append(f"- 🔎 风险提示:{'、'.join(p['风险提示'])} —— 先人工复核再执行")
    if p["需本人确认"]: lines.append(f"- ⚠️ 需本人确认:{'、'.join(p['需本人确认'])}")
    if p["先问清(最多5个)"]:
        lines += ["", "## 先问清"] + [f"- [ ] {q}" for q in p["先问清(最多5个)"]]
    lines += ["", "## 流水线"] + [f"- [ ] {s['阶段']}:{s['完成标准']} → 产出「{s['产出']}」" for s in p["流水线"]]
    if p["报价门禁"]:
        q = p["报价门禁"]
        lines += ["", f"## 报价门禁\n- ¥{q['price']} / 约{q['hours']}h+改稿{q['revisions']}次 = 有效时薪 ¥{q['effective_hourly']} → {q['verdict']}"]
    lines += ["", f"## 跟进\n- 第2天 {p['跟进日期'][0]}、第5天 {p['跟进日期'][1]}(无回复再跟,不连环催)",
              "", f"## 验收\n- {p['验收']}"]
    return "\n".join(lines) + "\n"

def main(argv=None):
    ap = argparse.ArgumentParser(description="一句话自动化流水线")
    ap.add_argument("task", nargs="?", default="")
    ap.add_argument("--price", type=float); ap.add_argument("--hours", type=float)
    ap.add_argument("--revisions", type=int, default=2)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--batch", help="每行一个任务的txt"); ap.add_argument("--out", help="输出md路径")
    a = ap.parse_args(argv)
    try:
        if a.batch:
            with open(a.batch, encoding="utf-8") as f:
                tasks = [l.strip() for l in f if l.strip()]
        else:
            tasks = [a.task] if a.task.strip() else []
        if not tasks:
            raise ValueError("给一句话任务,或 --batch tasks.txt(文件不能为空)")
        plans = [build(t, a.price, a.hours, a.revisions) for t in tasks]
    except (ValueError, OSError) as e:
        print(f"输入不合法:{e}", file=sys.stderr)
        return 3
    out = json.dumps(plans if len(plans) > 1 else plans[0], ensure_ascii=False, indent=2) if a.json \
        else "\n---\n".join(to_md(p) for p in plans)
    if a.out:
        try:
            with open(a.out, "w", encoding="utf-8") as f:
                f.write(out)
        except OSError as e:
            print(f"输入不合法:写不出文件:{e}", file=sys.stderr)
            return 3
        print(f"已写 {a.out}({len(plans)}单)")
    else:
        print(out)
    return 2 if any(p["红线命中"] for p in plans) else 0

if __name__ == "__main__":
    sys.exit(main())
