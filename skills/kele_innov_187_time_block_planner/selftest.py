#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "时间块" in text, "missing keyword 时间块"
assert "name: kele_innov_187_time_block_planner" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def fits(task_minutes,block_minutes,buffer=10):
    return task_minutes+buffer<=block_minutes
assert fits(40,60) is True
assert fits(55,60) is False
assert fits(50,60,10) is True
print("PASS kele_innov_187_time_block_planner")
