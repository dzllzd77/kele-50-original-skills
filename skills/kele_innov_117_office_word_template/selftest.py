import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","Word模板","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def style_ok(name):
    return name in ['标题1','标题2','标题3','正文','表格']
assert style_ok('标题1') and not style_ok('随便写')
print("PASS kele_innov_117_office_word_template")
