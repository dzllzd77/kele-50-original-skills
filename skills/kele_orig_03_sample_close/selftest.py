import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def sample_ratio(sample,full):
    return round(sample/full,2) if full else 0
assert sample_ratio(15,45)==0.33
assert sample_ratio(0,45)==0
print("PASS kele_orig_03_sample_close")
