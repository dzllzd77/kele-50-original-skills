#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "行动项" in text, "missing keyword 行动项"
assert "name: kele_innov_183_meeting_action_tracker" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def status_of(done,overdue):
    if done: return '已完成'
    return '逾期' if overdue else '进行中'
assert status_of(True,True)=='已完成'
assert status_of(False,True)=='逾期'
assert status_of(False,False)=='进行中'
print("PASS kele_innov_183_meeting_action_tracker")
