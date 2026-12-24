import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","演讲者备注","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def allocate(total,pages):
    return round(total/pages,1) if pages else 0
assert allocate(600,10)==60.0 and allocate(600,0)==0
print("PASS kele_innov_108_ppt_speaker_notes")
