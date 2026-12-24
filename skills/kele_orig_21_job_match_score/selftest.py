#!/usr/bin/env python3
"""自测：无密钥校验 + 小逻辑断言（岗位匹配评分）"""
import pathlib, re, sys
here = pathlib.Path(__file__).resolve().parent
text = (here/"SKILL.md").read_text(encoding="utf-8")
for sec in ["## 用途","## 输入","## 步骤","## 输出","## 红线"]:
    assert sec in text, f"缺少章节 {sec}"
for kw in ["不编造经历","不写不会编程","不把编程技能归本人","英文硬要求跳过","面试薪资入职须本人确认"]:
    assert kw in text, f"缺少红线 {kw}"
assert not re.search(r"1[3-9]\d{9}", text), "疑似真实手机号"
assert not re.search(r"(sk-|api[_-]?key\s*[:=]|Bearer\s+[A-Za-z0-9])", text, re.I), "疑似密钥"
def total(a,b,c,d):
    return a+b+c+d
assert total(25,20,15,15)==75
assert total(10,10,10,10)==40
def tier(s):
    return "先投" if s>=75 else ("备投" if s>=55 else "跳过")
assert tier(75)=="先投" and tier(60)=="备投" and tier(40)=="跳过"
print("PASS kele_orig_21_job_match_score")
