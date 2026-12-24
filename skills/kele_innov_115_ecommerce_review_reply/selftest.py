import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","差评回复","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def reply_ok(t):
    return '抱歉' in t and ('处理' in t or '联系' in t)
assert reply_ok('非常抱歉，我们马上处理，请联系客服') and not reply_ok('亲您误会了')
print("PASS kele_innov_115_ecommerce_review_reply")
