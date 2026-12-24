import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","转人工","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def need_human(text):
    return any(k in text for k in ['退款','投诉','差评','律师'])
assert need_human('我要退款') and not need_human('几点发货')
print("PASS kele_innov_112_ai_service_escalation")
