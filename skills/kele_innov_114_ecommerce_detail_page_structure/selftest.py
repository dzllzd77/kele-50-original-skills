import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","详情页结构","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def screens_ok(screens):
    return screens and screens[0]=='钩子' and screens[-1]=='售后'
assert screens_ok(['钩子','卖点','规格','售后']) and not screens_ok(['卖点'])
print("PASS kele_innov_114_ecommerce_detail_page_structure")
