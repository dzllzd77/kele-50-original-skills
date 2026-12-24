#!/usr/bin/env python3
"""核心·澄清与规格 专属自测"""
BLOCK=["保证金","入会费","垫付","绑卡","签约","预付","培训费"]
HIGH=["价格","截止","付款","素材","页数","验收"]
def classify(q):
    if any(k in q for k in BLOCK): return "block"
    if any(k in q for k in HIGH): return "must_ask"
    return "default"
assert classify("要交保证金吗")=="block"
assert classify("先垫付材料费")=="block"
assert classify("截止时间哪天")=="must_ask"
assert classify("喜欢蓝色吗")=="default"
assert classify("签约后付款")=="block"  # block优先于must_ask
print("PASS")
