import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","标题卖点","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def title_len_ok(t,limit=60):
    return 0<len(t)<=limit
assert title_len_ok('纯棉短袖 透气 夏季通勤') and not title_len_ok('')
print("PASS kele_innov_113_ecommerce_title_selling_points")
