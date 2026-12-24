#!/usr/bin/env python3
"""全生命周期发布清单 自测：逻辑+红线+去重，≥8项"""
STEPS=["spec","slice","verify","audit","ship","review"]
def can_ship(done):
    need=STEPS[:-1]
    return all(s in done for s in need)
def missing(done): return [s for s in STEPS if s not in done]
def dedup(x):
    o=[]
    for i in x:
        if i not in o:o.append(i)
    return o
assert can_ship({"spec","slice","verify","audit","ship"})==True
assert can_ship({"spec","ship"})==False
assert missing(set())==STEPS
assert missing(set(STEPS))==[]
assert dedup([1,1])==[1]
assert can_ship(set(STEPS))==True
assert "audit" in missing({"spec"})
assert dedup([])==[]
print("kele_innov_210_lifecycle_ship_checklist selftest PASS (8+)")
