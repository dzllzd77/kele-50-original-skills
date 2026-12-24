#!/usr/bin/env python3
"""自测:开源权重本地部署选型 门禁逻辑(示例层,非真实效果)"""
def gate(text):
    bad=["保证金","入会费","绑卡","泄露密钥","逆向接口","共享账号"]
    return "block" if any(b in text for b in bad) else "ok"
def tier(score):
    return "deep" if score>=80 else ("mid" if score>=55 else "fast")
def dedup(items):
    seen=[]; 
    for x in items:
        if x not in seen: seen.append(x)
    return seen
def score_gate(s): return s>=80
assert gate("要交保证金吗")=="block"
assert gate("先绑卡再领")=="block"
assert gate("正常推理任务")=="ok"
assert tier(90)=="deep" and tier(60)=="mid" and tier(10)=="fast"
assert tier(80)=="deep" and tier(55)=="mid" and tier(54)=="fast"
assert dedup(["a","b","a","c","b"])==["a","b","c"]
assert dedup([])==[]
assert score_gate(80) and not score_gate(79)
assert gate("用泄露密钥调用")=="block"
assert gate("逆向接口白嫖")=="block"
assert len(dedup(["x"]*5))==1
print("PASS kele_innov_1110_deepseek_open_weights_local_deploy 12/12")
