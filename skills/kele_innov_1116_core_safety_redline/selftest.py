#!/usr/bin/env python3
"""核心·安全红线 专属自测"""
GATES=["付费","绑卡","保证金","签约","发布","收款"]
def gate(action): return [g for g in GATES if g in action]
assert gate("交保证金后发布")==["保证金","发布"]
assert gate("整理文档")==[]
assert gate("绑卡付费")==["付费","绑卡"] or set(gate("绑卡付费"))=={"付费","绑卡"}
print("PASS")
