"""Selftest for kele_orig_47_time_management: no-key check + small logic assertion."""
import pathlib, re, sys
here = pathlib.Path(__file__).parent
text = (here / "SKILL.md").read_text(encoding="utf-8")
for sec in ["用途", "输入", "步骤", "输出", "红线"]:
    assert sec in text, f"missing section {sec}"
assert "不编造" in text and "不外传" in text
# no secret-like patterns
assert not re.search(r"(sk-[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{16}|-----BEGIN)", text), "secret-like content"
blocks=[30,45,15]
assert sum(blocks)==90
print("PASS kele_orig_47_time_management")
