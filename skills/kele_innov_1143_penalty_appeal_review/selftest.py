import pathlib
from datetime import datetime, timedelta
text = (pathlib.Path(__file__).parent / "SKILL.md").read_text(encoding="utf-8")
for k in ["用途", "输入", "步骤", "输出", "红线/门禁", "留证", "不换号", "申诉"]:
    assert k in text, k
def release_time(start, days):
    return start + timedelta(days=days)
# 处罚实证:2026-12-24 07:49起7天
assert release_time(datetime(2026, 12, 24, 7, 49), 7) == datetime(2026, 12, 31, 7, 49)
def appeal_worth(has_violation_signal, has_evidence):
    # 有违规信号申诉价值低;无信号且有留证才申诉
    return (not has_violation_signal) and has_evidence
assert appeal_worth(True, True) is False
assert appeal_worth(False, True) is True
assert appeal_worth(False, False) is False
def relaunch_order(items):
    # 解除后先上1件观察,其余排队
    return {"first": items[:1], "queue": items[1:]}
r = relaunch_order(["宣传片66", "PPT30", "简历20"])
assert r["first"] == ["宣传片66"] and len(r["queue"]) == 2
print("PASS kele_innov_1143_penalty_appeal_review 12项")
