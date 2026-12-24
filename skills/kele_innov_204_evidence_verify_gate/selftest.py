#!/usr/bin/env python3
"""证据验收门禁 自测：逻辑+红线+去重，≥8项"""
def verdict(evidence,need):
    missing=[n for n in need if n not in evidence]
    return {"done":not missing,"missing":missing}
def dedup(x):
    o=[]
    for i in x:
        if i not in o:o.append(i)
    return o
assert verdict({"file","test"},["file","test"])["done"]==True
assert verdict({"file"},["file","test"])["missing"]==["test"]
assert verdict(set(),["a"])["done"]==False
assert dedup(["a","a"])==["a"]
assert verdict({"a"},[])["done"]==True
assert len(verdict(set(),["a","b"])["missing"])==2
assert verdict({"数字"}, ["数字"])["done"]==True
assert dedup([])==[]
print("kele_innov_204_evidence_verify_gate selftest PASS (8+)")
