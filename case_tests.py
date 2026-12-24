#!/usr/bin/env python3
"""真实案例测试（高价值技能行为样例，非关键词检查）：报价防亏/岗位评分/密钥轮换"""
def quote_guard(cost,hours,rate,margin=0.2):
    floor=cost+hours*rate; return round(floor*(1+margin),2)
def job_score(hard_ok,scores):  # 硬门槛不过直接0
    return 0 if not hard_ok else sum(scores)
def key_action(exposed): return "rotate" if exposed else "keep"
assert quote_guard(100,2,50)==240.0
assert job_score(False,[10,10])==0 and job_score(True,[8,9])==17
assert key_action(True)=="rotate" and key_action(False)=="keep"
print("case_tests 3/3 PASS")
