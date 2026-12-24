import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def hourly(amount,cost,hours):
    return round((amount-cost)/hours,2) if hours else 0
assert hourly(66,6,2)==30.0
assert hourly(30,0,0)==0
print("PASS kele_orig_10_order_cost_accounting")
