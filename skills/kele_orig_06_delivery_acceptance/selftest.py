import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def passed(checks):
    return all(checks.values()) and len(checks)>0
assert passed({'a':True,'b':True})
assert not passed({'a':True,'b':False})
print("PASS kele_orig_06_delivery_acceptance")
