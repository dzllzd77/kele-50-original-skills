import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","成果量化","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def is_quantified(s):
    return any(c.isdigit() for c in s)
assert is_quantified('每周发布3条短视频') and not is_quantified('负责短视频运营')
print("PASS kele_innov_110_resume_quantify_achievements")
