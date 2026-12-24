import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def wake_stage(days):
    return '回访' if days<=3 else ('新价值' if days<=30 else '降频')
assert wake_stage(3)=='回访' and wake_stage(20)=='新价值' and wake_stage(90)=='降频'
print("PASS kele_orig_08_repeat_purchase_wake")
