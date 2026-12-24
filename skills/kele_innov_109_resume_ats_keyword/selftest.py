import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","ATS关键词","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def coverage(resume,jd):
    hit=[w for w in jd if w in resume]
    return round(len(hit)/len(jd),2) if jd else 0
assert coverage('熟悉Excel与PPT',['Excel','PPT','SQL'])==0.67
print("PASS kele_innov_109_resume_ats_keyword")
