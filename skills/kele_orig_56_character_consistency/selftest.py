# -*- coding: utf-8 -*-
"""无密钥自测：校验 SKILL.md 章节与红线，并跑小逻辑断言。"""
import pathlib
here = pathlib.Path(__file__).parent
text = (here / "SKILL.md").read_text(encoding="utf-8")
for sec in ["## 用途", "## 输入", "## 步骤", "## 输出", "## 红线"]:
    assert sec in text, f"缺少章节 {sec}"
for kw in ["AI 生成声明", "片尾", "阿乐", "静态", "真动态", "不搬运", "不刷量"]:
    assert kw in text, f"红线缺少 {kw}"
for bad in ["sk-", "api_key", "password="]:
    assert bad not in text.lower(), "不应含密钥字样"

def shot_ok(check):
    """四项对照（脸/发型/服饰/配色）全过才算一致。"""
    return all(check.get(k) for k in ("脸", "发型", "服饰", "配色"))

def fixed_items_ok(n):
    return 1 <= n <= 7

assert shot_ok({"脸": True, "发型": True, "服饰": True, "配色": True})
assert not shot_ok({"脸": False, "发型": True, "服饰": True, "配色": True})
assert fixed_items_ok(5)
assert not fixed_items_ok(12)
print("PASS kele_orig_56_character_consistency")
