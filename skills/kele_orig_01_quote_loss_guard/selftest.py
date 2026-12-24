import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def floor_price(hours,rate,extra):
    return round(hours*rate+extra,2)
assert floor_price(2,30,6)==66
assert floor_price(1,20,0)==20
print("PASS kele_orig_01_quote_loss_guard")
