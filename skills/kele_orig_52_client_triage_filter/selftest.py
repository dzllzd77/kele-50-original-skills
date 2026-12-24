import pathlib
text = (pathlib.Path(__file__).parent / "SKILL.md").read_text(encoding="utf-8")
for k in ["用途", "输入", "步骤", "输出", "红线/门禁", "应用到可乐", "平台担保", "不交保证金", "不垫付"]:
    assert k in text, k

def triage(scores, red_flag=False):
    if red_flag:
        return "退出"
    total = sum(scores)
    assert len(scores) == 4 and all(0 <= s <= 2 for s in scores)
    return "A" if total >= 6 else ("B" if total >= 3 else "C")

assert triage([2, 2, 2, 1]) == "A"
assert triage([1, 1, 1, 1]) == "B"
assert triage([0, 1, 0, 1]) == "C"
assert triage([2, 2, 2, 2], red_flag=True) == "退出"  # 红旗一票否决
print("PASS kele_orig_52_client_triage_filter")
