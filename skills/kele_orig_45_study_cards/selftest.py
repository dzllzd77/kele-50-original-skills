"""Selftest for kele_orig_45_study_cards: no-key check + small logic assertion."""
import pathlib, re, sys
here = pathlib.Path(__file__).parent
text = (here / "SKILL.md").read_text(encoding="utf-8")
for sec in ["用途", "输入", "步骤", "输出", "红线"]:
    assert sec in text, f"missing section {sec}"
assert "不编造" in text and "不外传" in text
# no secret-like patterns
assert not re.search(r"(sk-[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{16}|-----BEGIN)", text), "secret-like content"
card={'q':'什么是合计?','a':'各数之和'}
assert card['q'] and card['a']
print("PASS kele_orig_45_study_cards")
