#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "公式审计" in text, "missing keyword 公式审计"
assert "name: kele_innov_182_sheet_formula_audit" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def audit_formula(f):
    issues=[]
    if f.count('(')!=f.count(')'): issues.append('括号不配平')
    if '/0' in f.replace(' ',''): issues.append('疑似除零')
    if '#REF' in f: issues.append('失效引用')
    return issues
assert audit_formula('=SUM(A1:A3)')==[]
assert '失效引用' in audit_formula('=#REF!+1')
assert '括号不配平' in audit_formula('=SUM(A1')
print("PASS kele_innov_182_sheet_formula_audit")
