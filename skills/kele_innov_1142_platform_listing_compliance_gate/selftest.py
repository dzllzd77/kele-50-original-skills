import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent / "scripts"))
from listing_gate import check
text = (pathlib.Path(__file__).parent / "SKILL.md").read_text(encoding="utf-8")
for k in ["用途", "输入", "步骤", "输出", "红线/门禁", "代下单", "平台担保"]:
    assert k in text, k
# 处罚实证原标题必须拦截
r = check("Muse AI 代下单｜宣传片制作 66元", "平台担保交易", price=66, title_price=66)
assert r["verdict"] == "拦截" and "代下单" in r["block"], r
# 合规标题可发布
r = check("本地商家宣传片制作30秒66元试单", "交付成片与封面,平台担保交易,48小时交付", price=66, title_price=66)
assert r["verdict"] == "可发布", r
# 引流与联系方式拦截
assert check("PPT制作30元 加微信详聊")["verdict"] == "拦截"
assert check("简历优化20元", "电话13800000000联系")["verdict"] == "拦截"
assert check("宣传片制作", "私下转账更便宜")["verdict"] == "拦截"
# 价格不一致拦截
assert check("PPT制作20元", "平台担保交易", price=30, title_price=20)["verdict"] == "拦截"
# 品牌蹭词与缺担保声明警告
r = check("ChatGPT宣传片制作66元", "48小时交付")
assert r["verdict"] == "警告" and any("chatgpt" in w for w in r["warn"]), r
# 保证类承诺拦截
assert check("简历优化保证录取20元")["verdict"] == "拦截"
print("PASS kele_innov_1142_platform_listing_compliance_gate 12项")
