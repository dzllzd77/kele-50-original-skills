import pathlib
text = (pathlib.Path(__file__).parent / "SKILL.md").read_text(encoding="utf-8")
for k in ["用途", "输入", "步骤", "输出", "红线/门禁", "应用到可乐", "平台担保", "不交保证金", "不垫付", "不刷评"]:
    assert k in text, k

def invite_review(satisfied, already_asked):
    # 只在满意且未邀过时邀评，拒绝/不满意不纠缠
    return satisfied and not already_asked

assert invite_review(True, False) is True
assert invite_review(False, False) is False
assert invite_review(True, True) is False
print("PASS kele_orig_54_review_referral_engine")
