#!/usr/bin/env python3
"""零依赖自测：不联网、不读密钥。校验 SKILL.md 章节与关键词，并跑主题小校验函数。"""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
text=open(os.path.join(HERE,"SKILL.md"),encoding="utf-8").read()
for sec in ["## 用途","## 适用输入","## 执行步骤","## 输出物","## 质量门禁/红线","## 应用点"]:
    assert sec in text, f"missing section {sec}"
assert "图表选型" in text, "missing keyword 图表选型"
assert "name: kele_innov_192_report_chart_selection" in text and "description:" in text
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, "need >=5 steps"
def pick_chart(relation):
    return {'趋势':'折线图','比较':'条形图','构成':'堆叠条形图','分布':'直方图','相关':'散点图'}.get(relation,'表格')
assert pick_chart('趋势')=='折线图'
assert pick_chart('相关')=='散点图'
assert pick_chart('未知')=='表格'
print("PASS kele_innov_192_report_chart_selection")
