import pathlib
text = (pathlib.Path(__file__).parent / "SKILL.md").read_text(encoding="utf-8")
for k in ["用途", "输入", "步骤", "输出", "红线/门禁", "应用到可乐", "平台担保", "不交保证金", "不垫付"]:
    assert k in text, k

def sellable_capacity(daily_hours, days, backlog_hours):
    gross = daily_hours * days
    return round(gross * 0.8 - backlog_hours, 2)  # 预留20%改稿

def can_promise(new_hours, capacity):
    return new_hours <= capacity

assert sellable_capacity(6, 7, 10) == 23.6
assert can_promise(4, 23.6) is True
assert can_promise(30, 23.6) is False  # 超卖必须顺延或拒绝
print("PASS kele_orig_53_capacity_schedule_promise")
