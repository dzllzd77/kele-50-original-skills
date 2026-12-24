"""Selftest for kele_orig_68_layered_summary: 章节/红线检查 + 数字回溯断言。"""
import pathlib, re

here = pathlib.Path(__file__).parent
text = (here / "SKILL.md").read_text(encoding="utf-8")
for sec in ["用途", "输入", "步骤", "输出", "红线"]:
    assert sec in text, f"missing section {sec}"
assert "不编造" in text and "不外传" in text
assert not re.search(r"(sk-[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{16}|-----BEGIN)", text), "secret-like content"

def numbers(s: str):
    return re.findall(r"\d+(?:\.\d+)?%?", s)

def check_summary(source: str, one_line: str, three_points: list) -> bool:
    """一句话版<=60字；摘要中每个数字必须能在原文找到。"""
    if len(one_line) > 60:
        return False
    src = set(numbers(source))
    return all(n in src for n in numbers(one_line + "".join(three_points)))

src = "本次活动截至12月31日，试单价66元，已有863位粉丝关注，转化率约3.5%。"
assert check_summary(src, "试单活动截至12月31日，试单价66元。", ["结论：活动进行中", "依据：863位粉丝", "行动：12月31日前下单"])
assert not check_summary(src, "试单价99元，包赚。", ["结论：稳赚"])  # 99不在原文
assert not check_summary(src, "长" * 61, ["结论：x"])  # 超60字
print("PASS kele_orig_68_layered_summary")
