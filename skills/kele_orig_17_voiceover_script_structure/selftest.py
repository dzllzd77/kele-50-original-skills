# -*- coding: utf-8 -*-
"""无密钥自测：校验 SKILL.md 章节与红线，并跑小逻辑断言。"""
import pathlib, sys
here = pathlib.Path(__file__).parent
text = (here / "SKILL.md").read_text(encoding="utf-8")
for sec in ["## 用途", "## 输入", "## 步骤", "## 输出", "## 红线"]:
    assert sec in text, f"缺少章节 {sec}"
for kw in ["AI 生成声明", "片尾", "阿乐", "静态", "真动态", "不搬运", "不刷量"]:
    assert kw in text, f"红线缺少 {kw}"
for bad in ["sk-", "api_key", "password="]:
    assert bad not in text.lower(), "不应含密钥字样"
def script_parts_ok(parts):
    return parts==['钩子','共鸣','方法','证据','行动']
assert script_parts_ok(['钩子','共鸣','方法','证据','行动'])
assert not script_parts_ok(['钩子','方法'])
print("PASS kele_orig_17_voiceover_script_structure")
