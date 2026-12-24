import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","团购套餐","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def discount(deal,regular):
    return round(deal/regular,2) if regular else 0
assert discount(66,100)==0.66 and discount(10,0)==0
print("PASS kele_innov_119_merchant_groupbuy_page")
