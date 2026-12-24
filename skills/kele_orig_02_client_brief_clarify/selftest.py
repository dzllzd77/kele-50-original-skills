import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def missing(brief,required):
    return [k for k in required if not brief.get(k)]
assert missing({'a':1},['a','b'])==['b']
assert missing({'a':1,'b':2},['a','b'])==[]
print("PASS kele_orig_02_client_brief_clarify")
