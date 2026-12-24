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

def ok_len(s): return len(s) <= 150
assert ok_len("您好，我定位AI内容运营，想投贵司该岗位，作品与简历附上，不方便完全没关系。")
assert not ok_len("长" * 151)
def can_ask_again(days_since, declined):
    return (not declined) or days_since >= 30
assert can_ask_again(0, False) and not can_ask_again(7, True) and can_ask_again(30, True)
print("PASS kele_orig_60_referral_ask")
