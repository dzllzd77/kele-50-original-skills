#!/usr/bin/env python3
"""核心·证据验收 专属自测"""
def verdict(evidence,need):
    missing=[n for n in need if n not in evidence]
    return {"done":not missing,"missing":missing}
assert verdict({"file"},{"file","test"})["missing"]==["test"]
assert verdict({"file","test"},{"file","test"})["done"]
assert not verdict(set(),{"file"})["done"]
print("PASS")
