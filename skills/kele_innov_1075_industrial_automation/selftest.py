#!/usr/bin/env python3
"""工业品B2B销售自动化流水线 自测:12项,含保证金红线/去重/评分边界,无恒真断言"""
BLOCK=["保证金","入会费","垫付","绑卡","预付培训费"]
def gate(q):
    return "block" if any(k in q for k in BLOCK) else "ok"
def dedup(xs):
    out=[]
    for x in xs:
        if x not in out: out.append(x)
    return out
def verdict(score,redline=False):
    if redline: return "退回"
    return "过线" if score>=80 else "不过线"
def floor_price(hours,rate,cost,risk):
    return hours*rate+cost+risk
assert gate("要交保证金吗")=="block"
assert gate("先交入会费")=="block"
assert gate("需要垫付吗")=="block"
assert gate("正常交付流水线说明")=="ok"
assert dedup(["a","a","b"])==["a","b"]
assert dedup([])==[]
assert dedup([1,2,1,3])==[1,2,3]
assert verdict(80)=="过线"
assert verdict(79)=="不过线"
assert verdict(100,redline=True)=="退回"
assert floor_price(2,30,0,6)==66
assert floor_price(0,30,10,5)==15
print("kele_innov_1075_industrial_automation selftest PASS (12)")
