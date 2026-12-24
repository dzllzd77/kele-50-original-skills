import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","15秒裁切","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def fits_15s(parts):
    return sum(parts)<=15
assert fits_15s([3,8,4]) and not fits_15s([5,9,4])
print("PASS kele_innov_105_promo_film_15s_cutdown")
