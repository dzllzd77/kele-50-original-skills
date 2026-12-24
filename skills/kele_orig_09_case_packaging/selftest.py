import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def can_publish(auth):
    return auth in ('可公开','打码公开')
assert can_publish('打码公开') and not can_publish('不可公开')
print("PASS kele_orig_09_case_packaging")
