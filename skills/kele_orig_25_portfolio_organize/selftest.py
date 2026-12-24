#!/usr/bin/env python3
"""自测：无密钥校验 + 小逻辑断言（作品集整理）"""
import pathlib, re, sys
here = pathlib.Path(__file__).resolve().parent
text = (here/"SKILL.md").read_text(encoding="utf-8")
for sec in ["## 用途","## 输入","## 步骤","## 输出","## 红线"]:
    assert sec in text, f"缺少章节 {sec}"
for kw in ["不编造经历","不写不会编程","不把编程技能归本人","英文硬要求跳过","面试薪资入职须本人确认"]:
    assert kw in text, f"缺少红线 {kw}"
assert not re.search(r"1[3-9]\d{9}", text), "疑似真实手机号"
assert not re.search(r"(sk-|api[_-]?key\s*[:=]|Bearer\s+[A-Za-z0-9])", text, re.I), "疑似密钥"
def sort_by_rel(items):
    return sorted(items, key=lambda x:-x[1])
assert sort_by_rel([("a",3),("b",9),("c",5)])==[("b",9),("c",5),("a",3)]
print("PASS kele_orig_25_portfolio_organize")
