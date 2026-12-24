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

def rate(a, b): return round(a / b, 4) if b else 0
assert rate(10, 50) == 0.2 and rate(0, 0) == 0
def verdict(n, reply_rate):
    if n < 20: return "样本不足"
    return "加码" if reply_rate >= 0.15 else ("观察" if reply_rate >= 0.05 else "降频")
assert verdict(10, 0.5) == "样本不足"
assert verdict(50, 0.2) == "加码" and verdict(50, 0.1) == "观察" and verdict(50, 0.02) == "降频"
print("PASS kele_orig_61_channel_review")
