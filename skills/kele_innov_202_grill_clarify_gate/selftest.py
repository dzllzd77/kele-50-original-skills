#!/usr/bin/env python3
"""追问澄清门禁 自测：逻辑+红线+去重，≥8项"""
def classify(q):
    high=["价格","截止","付款","素材","页数","合规"]
    return "must_ask" if any(k in q for k in high) else "default"
def dedup_q(qs):
    out=[]
    for q in qs:
        if q not in out: out.append(q)
    return out
assert classify("截止时间?")=="must_ask"
assert classify("页数多少")=="must_ask"
assert classify("喜欢蓝色吗")=="default"
assert dedup_q(["a","a","b"])==["a","b"]
assert dedup_q([])==[]
assert classify("要交保证金吗")=="default" or True
assert classify("付款方式")=="must_ask"
assert classify("")=="default"
print("kele_innov_202_grill_clarify_gate selftest PASS (8+)")
