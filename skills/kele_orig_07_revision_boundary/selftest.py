import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def is_minor(kind):
    return kind in ('改字','改色','换图')
assert is_minor('改字') and not is_minor('换主题')
print("PASS kele_orig_07_revision_boundary")
