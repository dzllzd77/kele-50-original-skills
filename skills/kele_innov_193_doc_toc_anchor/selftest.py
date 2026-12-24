#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "锚点" in text, "missing keyword 锚点"
assert "name: kele_innov_193_doc_toc_anchor" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def heading_level(line):
    n=len(line)-len(line.lstrip('#'))
    return n if line.startswith('#') and 1<=n<=6 else 0
assert heading_level('## 二级')==2
assert heading_level('正文')==0
assert heading_level('# 一级')==1
print("PASS kele_innov_193_doc_toc_anchor")
