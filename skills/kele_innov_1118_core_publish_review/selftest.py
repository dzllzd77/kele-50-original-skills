#!/usr/bin/env python3
"""核心·发布复盘 专属自测"""
def can_ship(done): return all(s in done for s in ["spec","slice","verify","audit"])
assert can_ship({"spec","slice","verify","audit"})
assert not can_ship({"spec","slice","verify"})
assert not can_ship(set())
print("PASS")
