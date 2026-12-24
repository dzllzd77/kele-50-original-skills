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

def season_ok(episodes):
    """一季3-7集，每集问题不重复。"""
    return 3 <= len(episodes) <= 7 and len(set(episodes)) == len(episodes)

def cliffhanger_ok(s):
    return len(s.strip()) >= 8 and "下集更精彩" not in s

assert season_ok(["选工具", "写脚本", "做成片", "发抖音"])
assert not season_ok(["选工具", "选工具", "做成片"])
assert cliffhanger_ok("下一集揭晓66元宣传片的交付清单")
assert not cliffhanger_ok("下集更精彩")
print("PASS kele_orig_58_series_follow_collection")
