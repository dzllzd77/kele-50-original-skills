#!/usr/bin/env python3
"""核心·数字保真与来源 专属自测"""
def dedup_count(items): return len(set(items))
def can_conclude(n): return n>=30
assert dedup_count(["a","a","b"])==2
assert not can_conclude(29) and can_conclude(30)
print("PASS")
