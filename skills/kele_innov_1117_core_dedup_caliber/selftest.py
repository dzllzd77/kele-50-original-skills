#!/usr/bin/env python3
"""核心·去重与口径 专属自测"""
def dedup(items,seen):
    out,skip=[],[]
    for x in items:
        (skip if x in seen else out).append(x); seen.add(x)
    return out,skip
o,s=dedup(["a","b","a"],{"b"})
assert o==["a"] and s==["b","a"]
print("PASS")
