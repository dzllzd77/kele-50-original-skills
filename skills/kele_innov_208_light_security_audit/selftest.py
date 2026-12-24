#!/usr/bin/env python3
"""轻量安全审计 自测：逻辑+红线+去重，≥8项"""
def audit(items):
    red=[i for i in items if i.get("secret") or i.get("license")=="unknown"]
    return {"pass":not red,"blocked":len(red)}
def dedup(x):
    o=[]
    for i in x:
        if i not in o:o.append(i)
    return o
assert audit([{"license":"MIT"}])["pass"]==True
assert audit([{"secret":True}])["pass"]==False
assert audit([{"license":"unknown"}])["blocked"]==1
assert audit([])["pass"]==True
assert dedup([1,1,2])==[1,2]
assert audit([{"license":"MIT"},{"secret":True}])["blocked"]==1
assert audit([{"license":"Apache-2.0"}])["pass"]==True
assert dedup([])==[]
print("kele_innov_208_light_security_audit selftest PASS (8+)")
