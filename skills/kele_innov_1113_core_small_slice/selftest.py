#!/usr/bin/env python3
"""核心·小切片交付 专属自测"""
def slice_ok(part,total): return 0<part<=max(1,total*0.2)
assert slice_ok(2,10) and not slice_ok(5,10) and not slice_ok(0,10)
assert slice_ok(1,3)
print("PASS")
