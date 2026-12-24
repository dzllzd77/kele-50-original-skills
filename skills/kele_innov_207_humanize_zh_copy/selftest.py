#!/usr/bin/env python3
"""中文去AI味 自测：逻辑+红线+去重，≥8项"""
BAD=["首先","其次","综上所述","赋能","闭环"]
def score(text): return sum(1 for b in BAD if b in text)
def clean(text):
    for b in BAD: text=text.replace(b,"")
    return text.strip()
def dedup(x):
    o=[]
    for i in x:
        if i not in o:o.append(i)
    return o
assert score("首先赋能") ==2
assert score("帮门店卖货")==0
assert "赋能" not in clean("赋能商家")
assert dedup(["a","a"])==["a"]
assert clean("  你好  ")=="你好"
assert score("")==0
assert "首先" not in clean("首先做片")
assert dedup([])==[]
print("kele_innov_207_humanize_zh_copy selftest PASS (8+)")
