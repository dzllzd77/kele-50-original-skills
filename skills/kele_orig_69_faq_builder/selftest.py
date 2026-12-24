"""Selftest for kele_orig_69_faq_builder: 章节/红线检查 + 近似问题合并计数断言。"""
import pathlib, re
from collections import Counter

here = pathlib.Path(__file__).parent
text = (here / "SKILL.md").read_text(encoding="utf-8")
for sec in ["用途", "输入", "步骤", "输出", "红线"]:
    assert sec in text, f"missing section {sec}"
assert "不编造" in text and "不外传" in text
assert not re.search(r"(sk-[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{16}|-----BEGIN)", text), "secret-like content"

# 关键词归类：命中同一组关键词的问题合并为一条标准问
RULES = [
    ("多少钱", ["多少钱", "价格", "报价", "收费"]),
    ("多久交付", ["多久", "几天", "交付时间", "什么时候好"]),
    ("能改吗", ["能改", "修改", "返工"]),
]

def standard_question(q: str) -> str:
    for std, keys in RULES:
        if any(k in q for k in keys):
            return std
    return "其他"

qs = ["做一条多少钱？", "价格是多少", "大概几天能交付？", "多久做好", "不满意能改吗？", "你们在哪"]
counts = Counter(standard_question(q) for q in qs)
assert counts == {"多少钱": 2, "多久交付": 2, "能改吗": 1, "其他": 1}, counts
ranked = [q for q, _ in counts.most_common()]
assert ranked[0] in ("多少钱", "多久交付") and ranked[-1] == "其他"
print("PASS kele_orig_69_faq_builder")
