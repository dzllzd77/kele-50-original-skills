import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["name:","description:","用途","适用输入","执行步骤","输出物","质量门禁/红线","报价或应用点","月度复盘","平台担保","不交保证金"]:
    assert k in text, k
steps=[l for l in text.splitlines() if l[:2] in ("1.","2.","3.","4.","5.","6.")]
assert len(steps)>=5, steps
def completion(done,planned):
    return round(done/planned,2) if planned else 0
assert completion(9,10)==0.9 and completion(1,0)==0
print("PASS kele_innov_120_client_monthly_report")
