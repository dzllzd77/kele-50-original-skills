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
def hook_ok(s):
    return 6 <= len(s.strip()) <= 24 and not s.strip().startswith(('大家好','今天我们'))
assert hook_ok('不会编程，也能让AI交活')
assert not hook_ok('大家好今天我们来聊聊')
assert not hook_ok('短')
print("PASS kele_orig_11_three_second_hook")
