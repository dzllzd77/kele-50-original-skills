#!/usr/bin/env python3
"""追问澄清门禁 自测：必问/默认/拦截三栏，含保证金红线，≥8项无恒真断言"""
BLOCK=["保证金","入会费","垫付","绑卡","签约","预付","培训费"]
HIGH=["价格","截止","付款","素材","页数","合规","预算","验收"]
def classify(q):
    if any(k in q for k in BLOCK): return "block"
    if any(k in q for k in HIGH): return "must_ask"
    return "default"
def dedup_q(qs):
    out=[]
    for q in qs:
        if q not in out: out.append(q)
    return out
assert classify("要交保证金吗")=="block"
assert classify("先交入会费")=="block"
assert classify("需要垫付吗")=="block"
assert classify("截止时间?")=="must_ask"
assert classify("页数多少")=="must_ask"
assert classify("付款方式")=="must_ask"
assert classify("喜欢蓝色吗")=="default"
assert classify("")=="default"
assert dedup_q(["a","a","b"])==["a","b"]
assert dedup_q([])==[]
print("kele_innov_202_grill_clarify_gate selftest PASS (10)")
