#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "读书笔记" in text, "missing keyword 读书笔记"
assert "name: kele_innov_197_reading_notes_action" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def action_ready(action,days):
    return bool(action.strip()) and 1<=days<=7
assert action_ready('写一版报价表',3) is True
assert action_ready('',3) is False
assert action_ready('长期规划',30) is False
print("PASS kele_innov_197_reading_notes_action")
