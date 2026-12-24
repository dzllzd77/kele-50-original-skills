import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "kele_innov_1142_platform_listing_compliance_gate" / "scripts"))
from listing_gate import check
text = (pathlib.Path(__file__).parent / "SKILL.md").read_text(encoding="utf-8")
for k in ["用途", "输入", "步骤", "输出", "红线/门禁", "平台担保"]:
    assert k in text, k
# 三件改写示例必须过门禁(可发布)
cases = [
    ("本地商家宣传片制作30秒66元试单", "成片与封面,48小时交付,平台担保交易", 66),
    ("PPT制作美化10页内30元", "源文件交付,改稿1次,平台担保交易", 30),
    ("简历优化排版20元一版", "目标岗位定制,不承诺录用,平台担保交易", 20),
]
for title, desc, price in cases:
    r = check(title, desc, price=price, title_price=price)
    assert r["verdict"] == "可发布", (title, r)
    assert len(title) <= 30, title
# 旧标题必须被拦截(对照)
assert check("Muse AI 代下单｜PPT制作30元", "平台担保交易")["verdict"] == "拦截"
print("PASS kele_innov_1144_compliant_listing_rewrite 11项")
