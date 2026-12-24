#!/usr/bin/env python3
"""一句话自动化流水线:一句大白话 -> 可执行计划+报价门禁+红线拦截+跟进节奏。
零依赖、不联网、不读密钥。用法:
  python3 autoflow.py "客户要66元宣传片,明天交" --price 66 --hours 1.5 --revisions 2
  python3 autoflow.py "帮我投上海AI运营岗" --json
  python3 autoflow.py --batch tasks.txt --out plan.md
"""
import argparse, json, re, sys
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
REDLINES = ["保证金", "入会费", "刷单", "垫付", "私下转账", "绕过平台", "刷量", "买粉", "搬运他人",
            "泄露密钥", "共享账号", "盗版", "破解", "保证赚钱", "保证涨粉", "日赚"]
CONFIRM = ["付费", "绑卡", "会员", "签约", "收款", "面试时间", "入职", "发布"]

def classify(text):
    low = text.lower(); best, score = "办公交付", 0
    for name, (keys, _, _) in DOMAINS.items():
        s = sum(1 for k in keys if k.lower() in low)
        if s > score: best, score = name, s
    return best

def scan(text):
    return [w for w in REDLINES if w in text], [w for w in CONFIRM if w in text]

def quote_guard(price, hours, revisions, floor=50.0):
    if price is None or not hours: return None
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
    today = today or date.today()
    domain = classify(task)
    red, confirm = scan(task)
    stages = [{"阶段": n, "完成标准": c, "产出": o} for n, c, o in DOMAINS[domain][2]]
    return {
        "任务": task, "领域": domain, "状态": "拦截:命中红线" if red else "可执行",
        "红线命中": red, "需本人确认": confirm,
        "先问清(最多5个)": missing_info(domain, task),
        "流水线": stages,
        "报价门禁": quote_guard(price, hours, revisions),
        "跟进日期": [(today + timedelta(days=d)).isoformat() for d in (2, 5)],
        "验收": "每阶段产出附证据(文件/截图/记录),没证据不报完成",
    }

def to_md(p):
    lines = [f"# 自动化执行单:{p['任务']}", "", f"- 领域:{p['领域']}  状态:{p['状态']}"]
    if p["红线命中"]: lines.append(f"- ⛔ 红线:{'、'.join(p['红线命中'])} —— 停下,不执行")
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
    tasks = [l.strip() for l in open(a.batch, encoding="utf-8") if l.strip()] if a.batch else [a.task]
    if not tasks or not tasks[0]:
        ap.error("给一句话任务,或 --batch tasks.txt")
    plans = [build(t, a.price, a.hours, a.revisions) for t in tasks]
    out = json.dumps(plans if len(plans) > 1 else plans[0], ensure_ascii=False, indent=2) if a.json \
        else "\n---\n".join(to_md(p) for p in plans)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(out); print(f"已写 {a.out}({len(plans)}单)")
    else:
        print(out)
    return 2 if any(p["红线命中"] for p in plans) else 0

if __name__ == "__main__":
    sys.exit(main())
