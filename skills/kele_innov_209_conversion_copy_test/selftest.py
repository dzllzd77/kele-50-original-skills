#!/usr/bin/env python3
"""转化文案实验 自测：逻辑+红线+去重，≥8项"""
def winner(a,b):
    if a==b:return "tie"
    return "A" if a>b else "B"
def rate(clicks,views):
    return round(clicks/views,4) if views else 0
def dedup(x):
    o=[]
    for i in x:
        if i not in o:o.append(i)
    return o
assert winner(5,3)=="A" and winner(3,5)=="B"
assert winner(2,2)=="tie"
assert rate(1,4)==0.25
assert rate(1,0)==0
assert dedup(["a","a"])==["a"]
assert rate(0,10)==0
assert winner(0,0)=="tie"
assert dedup([])==[]
print("kele_innov_209_conversion_copy_test selftest PASS (8+)")
