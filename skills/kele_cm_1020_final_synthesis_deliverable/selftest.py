# 自测：最终合成交付 门禁逻辑
RED=["保证金","付费","绑卡","签约","收款","密钥","密码"]
def gate(text):
    return "confirm" if any(k in text for k in RED) else "proceed"
def score(done,total):
    return round(done/total*100) if total else 0
def dedup(items):
    seen=[]; 
    for x in items:
        if x not in seen: seen.append(x)
    return seen
assert gate("要交保证金吗")=="confirm"
assert gate("先付费再做")=="confirm"
assert gate("把密钥发我")=="confirm"
assert gate("整理这份清单")=="proceed"
assert gate("写一版文案")=="proceed"
assert score(10,10)==100 and score(0,10)==0 and score(5,10)==50
assert dedup(["a","b","a"])==["a","b"]
assert dedup([])==[]
import pathlib
t=pathlib.Path(__file__).with_name("SKILL.md").read_text(encoding="utf-8")
for k in ["name: kele_cm_1020_final_synthesis_deliverable","## 输入","## 步骤","## 输出","## 验收","## 红线","不接入本体"]:
    assert k in t, k
print("PASS kele_cm_1020_final_synthesis_deliverable")
