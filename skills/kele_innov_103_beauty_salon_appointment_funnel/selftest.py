import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","美业预约","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def has_next_step(text):
    return any(k in text for k in ['几点','时段','预约','明天','今天'])
assert has_next_step('明天两点或四点，您选哪个时段？')
assert not has_next_step('好的亲')
print("PASS kele_innov_103_beauty_salon_appointment_funnel")
