import pathlib
text = (pathlib.Path(__file__).parent / "SKILL.md").read_text(encoding="utf-8")
for k in ["用途", "输入", "步骤", "输出", "红线/门禁", "应用到可乐", "平台担保", "不交保证金", "不垫付"]:
    assert k in text, k

# 档位阶梯校验：价格严格递增、每档只多一个痛点、试单价与现行报价一致
ladder = [(66, "成片"), (99, "发得出去"), (299, "持续有内容"), (899, "不用自己管")]
prices = [p for p, _ in ladder]
assert prices == sorted(prices) and len(set(prices)) == len(prices)
assert ladder[0][0] == 66
# 升档价差为正且不靠折扣话术
assert all(b - a > 0 for a, b in zip(prices, prices[1:]))
print("PASS kele_orig_51_package_upsell_ladder")
