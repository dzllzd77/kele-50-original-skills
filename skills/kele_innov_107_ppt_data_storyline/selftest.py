import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","数据故事线","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def chart_for(kind):
    return {'对比':'柱状图','趋势':'折线图','占比':'条形图'}.get(kind,'表格')
assert chart_for('趋势')=='折线图' and chart_for('其他')=='表格'
print("PASS kele_innov_107_ppt_data_storyline")
