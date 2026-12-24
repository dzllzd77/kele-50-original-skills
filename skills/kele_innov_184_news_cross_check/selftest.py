#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "交叉核验" in text, "missing keyword 交叉核验"
assert "name: kele_innov_184_news_cross_check" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def credibility(source_count,conflict):
    if conflict: return '有冲突待核'
    return '多源共识' if source_count>=2 else '单源待证'
assert credibility(3,False)=='多源共识'
assert credibility(1,False)=='单源待证'
assert credibility(3,True)=='有冲突待核'
print("PASS kele_innov_184_news_cross_check")
