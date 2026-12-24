#!/usr/bin/env python3
import pathlib, re
here = pathlib.Path(__file__).resolve().parent
text = (here/"SKILL.md").read_text(encoding="utf-8")
for sec in ["## 用途","## 输入","## 步骤","## 输出","## 红线"]:
    assert sec in text, f"缺少章节 {sec}"
for kw in ["不编造经历","不写不会编程","不把编程技能归本人","英文硬要求跳过","面试薪资入职须本人确认"]:
    assert kw in text, f"缺少红线 {kw}"
assert not re.search(r"1[3-9]\d{9}", text), "疑似真实手机号"
assert not re.search(r"(sk-|api[_-]?key\s*[:=]|Bearer\s+[A-Za-z0-9])", text, re.I), "疑似密钥"

def tier(hours, self_only, commercial):
    if self_only: return "不代做"
    if hours > 3 or commercial: return "先谈范围"
    if hours > 1: return "先问清"
    return "可做"
assert tier(0.5, False, False) == "可做"
assert tier(2, False, False) == "先问清"
assert tier(5, False, False) == "先谈范围"
assert tier(1, False, True) == "先谈范围"
assert tier(0.5, True, False) == "不代做"
print("PASS kele_orig_59_test_task_boundary")
