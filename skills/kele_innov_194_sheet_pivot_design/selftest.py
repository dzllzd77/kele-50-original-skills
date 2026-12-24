#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "透视汇总" in text, "missing keyword 透视汇总"
assert "name: kele_innov_194_sheet_pivot_design" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def pivot_sum(rows,key,val):
    out={}
    for r in rows: out[r[key]]=out.get(r[key],0)+r[val]
    return out
assert pivot_sum([{'c':'甲','v':2},{'c':'甲','v':3},{'c':'乙','v':1}],'c','v')=={'甲':5,'乙':1}
print("PASS kele_innov_194_sheet_pivot_design")
