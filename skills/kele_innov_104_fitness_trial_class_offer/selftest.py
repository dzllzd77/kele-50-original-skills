import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","体验课邀约","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def seats_left(total,booked):
    return max(total-booked,0)
assert seats_left(10,3)==7 and seats_left(5,9)==0
print("PASS kele_innov_104_fitness_trial_class_offer")
