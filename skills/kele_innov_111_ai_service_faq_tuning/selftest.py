import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","未命中分析","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def hit_rate(hit,total):
    return round(hit/total,2) if total else 0
assert hit_rate(17,20)==0.85 and hit_rate(0,0)==0
print("PASS kele_innov_111_ai_service_faq_tuning")
