#!/usr/bin/env python3
"""私域转化流程自动化 自测:门禁+评分+红线+去重,10项"""
RED=["编造","刷单","保证金","泄露密钥"]
def gate(inp):
    need=["goal","materials","deadline","accept"]
    missing=[k for k in need if not inp.get(k)]
    red=[r for r in RED if r in str(inp.get("note",""))]
    return {"ok":not missing and not red,"missing":missing,"red":red}
def score(parts):
    return sum(parts) if all(0<=p<=20 for p in parts) and len(parts)==5 else -1
def dedup(items):
    seen=[]
    for x in items:
        if x not in seen: seen.append(x)
    return seen
ok={"goal":"私域转化流程自动化","materials":"用户标签与跟进节奏","deadline":"本周","accept":"转化率与退订率"}
assert gate(ok)["ok"]==True
assert gate({})["missing"]==["goal","materials","deadline","accept"]
assert gate({"goal":"x"})["ok"]==False
assert gate({**ok,"note":"需要编造数据"})["ok"]==False  # 红线拦截
assert gate({**ok,"note":"先交保证金"})["red"]==["保证金"]
assert score([20,20,20,20,20])==100
assert score([16,16,16,16,16])==80
assert score([21,0,0,0,0])==-1
assert dedup(["a","a","b","b","c"])==["a","b","c"]
assert dedup([])==[]
print("kele_innov_915_private_domain_automation selftest PASS (10)")
