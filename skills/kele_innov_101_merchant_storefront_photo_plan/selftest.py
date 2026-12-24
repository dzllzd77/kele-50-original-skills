import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","门头拍摄","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def shot_coverage(have,need):
    return round(len(set(have)&set(need))/len(need),2) if need else 0
assert shot_coverage(['门头','产品'],['门头','产品','环境','人物'])==0.5
assert shot_coverage([],['门头'])==0
print("PASS kele_innov_101_merchant_storefront_photo_plan")
