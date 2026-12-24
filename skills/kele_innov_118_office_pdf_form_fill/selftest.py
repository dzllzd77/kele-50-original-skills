import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","PDF表单","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def missing_required(row,required):
    return [k for k in required if not str(row.get(k,'')).strip()]
assert missing_required({'姓名':'张三','电话':''},['姓名','电话'])==['电话']
print("PASS kele_innov_118_office_pdf_form_fill")
