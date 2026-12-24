#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "预演" in text, "missing keyword 预演"
assert "name: kele_innov_186_decision_premortem" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def risk_level(prob,impact):
    score=prob*impact
    return '高' if score>=12 else ('中' if score>=6 else '低')
assert risk_level(4,4)=='高'
assert risk_level(2,3)=='中'
assert risk_level(1,2)=='低'
print("PASS kele_innov_186_decision_premortem")
