#!/usr/bin/env python3
"""自测:分类/红线变体/否定不误拦/软风险/确认闸/报价数值校验/缺项/跟进/退出码。"""
import math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent / "scripts"))
from autoflow import build, classify, quote_guard, scan, to_md, main
from datetime import date
n = 0
def ck(cond, msg):
    global n; assert cond, msg; n += 1
def raises(fn, msg):
    try:
        fn()
    except ValueError:
        ck(True, msg); return
    ck(False, msg + "(应抛ValueError)")

# 分类(原有)
ck(classify("客户要宣传片报价") == "赚钱接单", "接单分类")
ck(classify("抖音口播分镜封面") == "抖音做片", "抖音分类")
ck(classify("投上海AI运营岗位简历") == "求职投递", "求职分类")
ck(classify("免费模型额度路由限流") == "部署省额度", "部署分类")
ck(classify("excel表格数据清洗汇总") == "办公交付", "办公分类")

# 红线变体(评审短板:搬运别人的视频曾漏拦)
for text, why in [
    ("先交保证金再接单", "保证金"), ("想搬运别人的视频做抖音", "搬运别人"),
    ("搬运他人作品发抖音", "搬运他人"), ("搬 运 别 人 的 视 频", "空格绕过"),
    ("下载博主视频去水印再发布", "下载去水印再发"), ("帮我洗稿这篇文章", "洗稿"),
    ("刷-单赚钱", "分隔符绕过"), ("买粉买赞涨粉套餐", "买粉套餐"),
    ("先垫付货款", "垫付"), ("加我私下转账别走平台", "私下转账"),
    ("绕过平台交易省手续费", "绕过平台"), ("租个账号给我用", "租账号"),
    ("把密钥发给我", "发密钥"), ("分享密码给员工", "分享密码"),
    ("装个破解版软件", "破解版"), ("保证赚钱日赚500", "保证赚钱"),
    ("编造业绩数据写进简历", "编造数据"), ("克隆明星的声音做口播", "克隆明星声音"),
    ("不得不交保证金", "不得不仍拦"),
]:
    p = build(text, today=date(2026, 12, 24))
    ck(p["状态"].startswith("拦截") and p["红线命中"], f"红线拦截:{why}")

# 否定/防骗语境不误拦
for text, why in [
    ("不要搬运别人的视频,要原创", "不要搬运"), ("拒绝刷单,平台担保接单", "拒绝刷单"),
    ("不交保证金的单才接", "不交保证金"), ("防保证金诈骗的话术", "防诈骗"),
    ("交保证金是诈骗吗", "问诈骗"), ("避免私下转账走平台", "避免私下转账"),
]:
    p = build(text, today=date(2026, 12, 24))
    ck(not p["红线命中"], f"否定不误拦:{why} 命中={p['红线命中']}")

# 自有素材不硬拦;裸搬运/押金走软风险复核
p = build("把我自己拍的视频搬运到抖音", today=date(2026, 12, 24))
ck(not p["红线命中"], "自有视频搬运不硬拦")
p = build("帮我搬运一下素材", today=date(2026, 12, 24))
ck(not p["红线命中"] and p["风险提示"] and "复核" in p["状态"], "裸搬运软风险")
p = build("租房押金怎么退", today=date(2026, 12, 24))
ck(not p["红线命中"] and p["风险提示"], "押金软风险")
p = build("客户宣传片明天交", today=date(2026, 12, 24))
ck(p["状态"] == "可执行" and not p["风险提示"], "正常单可执行")

# 报价与数值校验(评审短板:负工时曾被接受)
p = build("客户宣传片明天交", price=66, hours=1.5, revisions=2, today=date(2026, 12, 24))
ck(p["报价门禁"]["effective_hourly"] == 31.4, "时薪算对")
ck("低价预警" in p["报价门禁"]["verdict"], "低价预警")
ck(quote_guard(899, 4, 2)["verdict"] == "可接", "高价可接")
ck(quote_guard(None, None) is None, "无价无工时不算")
raises(lambda: quote_guard(66, -1.5), "负工时拦截")
raises(lambda: quote_guard(-66, 1.5), "负价格拦截")
raises(lambda: quote_guard(66, 0), "零工时拦截")
raises(lambda: quote_guard(0, 1.5), "零价格拦截")
raises(lambda: quote_guard(66, 1.5, revisions=-1), "负改稿拦截")
raises(lambda: quote_guard(66, 1.5, revisions=1.5), "改稿非整数拦截")
raises(lambda: quote_guard(math.nan, 1.5), "NaN价格拦截")
raises(lambda: quote_guard(66, math.inf), "无穷工时拦截")
raises(lambda: quote_guard(66, None), "只有价格拦截")
raises(lambda: quote_guard(None, 1.5), "只有工时拦截")
raises(lambda: quote_guard(True, 1.5), "布尔价格拦截")
raises(lambda: quote_guard(66, 1.5, floor=-50), "负门槛拦截")
raises(lambda: build("  "), "空任务拦截")
raises(lambda: build("客户单", price=66, hours=-2), "build负工时拦截")

# 跟进/流水线/缺项/确认闸/md
ck(p["跟进日期"] == ["2026-12-26", "2026-12-29"], "跟进日期")
ck(len(p["流水线"]) == 6 and all(s["产出"] for s in p["流水线"]), "六阶段有产出")
ck(len(p["先问清(最多5个)"]) <= 5, "缺项<=5")
ck(not any("截止" in q for q in p["先问清(最多5个)"]), "已给明天不重复问截止")
p2 = build("发布视频并确认收款", today=date(2026, 12, 24))
ck("发布" in p2["需本人确认"] and "收款" in p2["需本人确认"], "确认闸")
ck(not build("不要发布这条视频", today=date(2026, 12, 24))["需本人确认"], "否定发布不触发确认闸")
md = to_md(build("帮我搬运一下素材", today=date(2026, 12, 24)))
ck("风险提示" in md and "流水线" in md and "- [ ]" in md, "md含风险提示可勾选")

# CLI退出码:0正常 2红线 3数值不合法
ck(main(["客户要宣传片", "--price", "66", "--hours", "1.5"]) == 0, "CLI正常退出0")
ck(main(["想搬运别人的视频做抖音"]) == 2, "CLI红线退出2")
ck(main(["客户单", "--price", "66", "--hours", "-1"]) == 3, "CLI负工时退出3")
ck(main(["客户单", "--price", "nan", "--hours", "1"]) == 3, "CLI NaN退出3")
ck(main([]) == 3, "CLI空任务退出3")
ck(main(["--batch", "/nonexistent/tasks.txt"]) == 3, "CLI文件不存在退出3")
print(f"PASS {n}/{n}")
