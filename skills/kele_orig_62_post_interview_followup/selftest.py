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

def followup_day(promised_days):
    return promised_days if promised_days else 5
assert followup_day(3) == 3 and followup_day(0) == 5 and followup_day(None) == 5
def can_follow(times_done): return times_done < 2
assert can_follow(0) and can_follow(1) and not can_follow(2)
print("PASS kele_orig_62_post_interview_followup")
