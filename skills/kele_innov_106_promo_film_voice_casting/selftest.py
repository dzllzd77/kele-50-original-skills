import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","配音选型","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def pick_voice(scores):
    return max(scores,key=scores.get)
assert pick_voice({'稳重':8,'亲切':9,'活力':7})=='亲切'
print("PASS kele_innov_106_promo_film_voice_casting")
