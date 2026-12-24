#!/usr/bin/env python3
"""自测：无密钥校验 + 小逻辑断言（入职清单）"""
import pathlib, re, sys
here = pathlib.Path(__file__).resolve().parent
text = (here/"SKILL.md").read_text(encoding="utf-8")
for sec in ["## 用途","## 输入","## 步骤","## 输出","## 红线"]:
    assert sec in text, f"缺少章节 {sec}"
for kw in ["不编造经历","不写不会编程","不把编程技能归本人","英文硬要求跳过","面试薪资入职须本人确认"]:
    assert kw in text, f"缺少红线 {kw}"
assert not re.search(r"1[3-9]\d{9}", text), "疑似真实手机号"
assert not re.search(r"(sk-|api[_-]?key\s*[:=]|Bearer\s+[A-Za-z0-9])", text, re.I), "疑似密钥"
def remaining(items):
    return [k for k,v in items.items() if not v]
assert remaining({"身份证":True,"合同":False})==["合同"]
assert remaining({"身份证":True})==[]
print("PASS kele_orig_30_onboarding_checklist")
