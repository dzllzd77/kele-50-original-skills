#!/usr/bin/env python3
"""渐进披露技能设计 自测：逻辑+红线+去重，≥8项"""
def check(name,desc,body_lines):
    errs=[]
    if not name:errs.append("name")
    if len(desc)<10:errs.append("desc")
    if body_lines>500:errs.append("too_long")
    return errs
def dedup(x):
    o=[]
    for i in x:
        if i not in o:o.append(i)
    return o
assert check("a","1234567890",100)==[]
assert "name" in check("","1234567890",10)
assert "desc" in check("a","短",10)
assert "too_long" in check("a","1234567890",501)
assert dedup([1,1])==[1]
assert check("a","1234567890",500)==[]
assert len(check("","",999))==3
assert dedup([])==[]
print("kele_innov_205_progressive_disclosure_skill selftest PASS (8+)")
