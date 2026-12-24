#!/usr/bin/env python3
"""先规格后动手 自测：逻辑+红线+去重，≥8项"""
def gate(spec):
    need=["goal","scope","not_do","accept","price"]
    missing=[k for k in need if not spec.get(k)]
    return {"ok":not missing,"missing":missing}
def dedup(items):
    seen=[] 
    for x in items:
        if x not in seen: seen.append(x)
    return seen
s={"goal":"30秒宣传片","scope":"剪辑字幕","not_do":"不拍实景","accept":"15MB内","price":66}
assert gate(s)["ok"]==True
assert gate({})["missing"]==["goal","scope","not_do","accept","price"]
assert gate({"goal":"x"})["ok"]==False
assert dedup(["a","a","b"])==["a","b"]
assert dedup([])==[]
assert gate({**s,"price":0})["ok"]==False  # 红线:价格未定拦截
assert "accept" in gate({"goal":"x","scope":"y"})["missing"]
assert len(gate(s)["missing"])==0
print("kele_innov_201_spec_before_build selftest PASS (8+)")
