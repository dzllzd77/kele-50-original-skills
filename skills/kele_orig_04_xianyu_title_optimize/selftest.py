import pathlib
text=(pathlib.Path(__file__).parent/"SKILL.md").read_text(encoding="utf-8")
for k in ["用途","输入","步骤","输出","红线/门禁","应用到可乐"]:
    assert k in text, k
def title_len_ok(t):
    return 10<=len(t)<=30
assert title_len_ok('本地商家AI宣传片66元试单')
assert not title_len_ok('短')
print("PASS kele_orig_04_xianyu_title_optimize")
