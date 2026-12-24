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

MOVES = {"固定", "推近", "拉远", "横移", "跟随"}

def shot_ok(moves, subject_y):
    """每镜头只一种运镜，主体在上三分之一附近（y为0-1，越小越靠上）。"""
    return len(moves) == 1 and moves[0] in MOVES and 0.15 <= subject_y <= 0.45

def adjacent_ok(a, b):
    return a != b

assert shot_ok(["推近"], 0.33)
assert not shot_ok(["推近", "横移"], 0.33)
assert not shot_ok(["固定"], 0.85)
assert adjacent_ok("全景", "中景")
assert not adjacent_ok("中景", "中景")
print("PASS kele_orig_57_vertical_composition_camera")
