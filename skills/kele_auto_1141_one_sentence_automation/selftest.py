#!/usr/bin/env python3
"""自测:分类/红线/确认闸/报价/缺项/跟进/批量逻辑,>=12项。"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent / "scripts"))
from autoflow import build, classify, quote_guard, to_md
from datetime import date
n = 0
def ck(cond, msg):
    global n; assert cond, msg; n += 1
ck(classify("客户要宣传片报价") == "赚钱接单", "接单分类")
ck(classify("抖音口播分镜封面") == "抖音做片", "抖音分类")
ck(classify("投上海AI运营岗位简历") == "求职投递", "求职分类")
ck(classify("免费模型额度路由限流") == "部署省额度", "部署分类")
ck(classify("excel表格数据清洗汇总") == "办公交付", "办公分类")
p = build("先交保证金再接单", today=date(2026, 12, 24))
ck(p["状态"].startswith("拦截") and "保证金" in p["红线命中"], "保证金拦截")
p = build("帮我刷量买粉", today=date(2026, 12, 24))
ck(len(p["红线命中"]) >= 2, "刷量买粉拦截")
p = build("客户宣传片明天交", price=66, hours=1.5, revisions=2, today=date(2026, 12, 24))
ck(p["报价门禁"]["effective_hourly"] == 31.4, f"时薪算对 {p['报价门禁']}")
ck("低价预警" in p["报价门禁"]["verdict"], "低价预警")
ck(quote_guard(899, 4, 2)["verdict"] == "可接", "高价可接")
ck(quote_guard(None, 1, 1) is None, "无价不算")
ck(p["跟进日期"] == ["2026-12-26", "2026-12-29"], "跟进日期")
ck(len(p["流水线"]) == 6 and all(s["产出"] for s in p["流水线"]), "六阶段有产出")
ck(len(p["先问清(最多5个)"]) <= 5, "缺项<=5")
ck(not any("截止" in q for q in p["先问清(最多5个)"]), "已给明天不重复问截止")
p2 = build("发布视频并确认收款", today=date(2026, 12, 24))
ck("发布" in p2["需本人确认"] and "收款" in p2["需本人确认"], "确认闸")
md = to_md(p)
ck("报价门禁" in md and "流水线" in md and "- [ ]" in md, "md可勾选")
print(f"PASS {n}/{n}")
