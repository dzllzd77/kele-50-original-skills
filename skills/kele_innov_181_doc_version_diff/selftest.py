#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "版本比对" in text, "missing keyword 版本比对"
assert "name: kele_innov_181_doc_version_diff" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def classify_change(old,new):
    if not old: return '新增'
    if not new: return '删除'
    return '相同' if old==new else '改写'
assert classify_change('','新段')=='新增'
assert classify_change('旧段','')=='删除'
assert classify_change('甲','乙')=='改写'
assert classify_change('甲','甲')=='相同'
print("PASS kele_innov_181_doc_version_diff")
