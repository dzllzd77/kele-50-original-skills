import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def next_day(stage):
    return {0:1,1:3,2:7}.get(stage,None)
assert next_day(0)==1 and next_day(2)==7 and next_day(3) is None
print("PASS kele_orig_05_dm_followup_rhythm")
