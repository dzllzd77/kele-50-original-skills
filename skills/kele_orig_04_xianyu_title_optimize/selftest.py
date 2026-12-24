import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "kele_innov_1142_platform_listing_compliance_gate" / "scripts"))
from listing_gate import check
text = (pathlib.Path(__file__).parent / "SKILL.md").read_text(encoding="utf-8")
for k in ["用途", "输入", "步骤", "输出", "红线/门禁", "应用到可乐", "代下单"]:
    assert k in text, k
def title_len_ok(t):
    return 10 <= len(t) <= 30
assert title_len_ok("本地商家宣传片制作30秒66元试单")
assert not title_len_ok("短")
# 处罚原标题拦截,改写标题可发布
assert check("Muse AI 代下单｜宣传片制作 66元", "平台担保交易")["verdict"] == "拦截"
assert check("本地商家宣传片制作30秒66元试单", "平台担保交易", price=66, title_price=66)["verdict"] == "可发布"
print("PASS kele_orig_04_xianyu_title_optimize")
