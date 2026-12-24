#!/usr/bin/env python3
"""DeepSeek·可验证推理流水线 专属自测"""
def tier(difficulty):
    return "直答" if difficulty<=2 else ("慢想" if difficulty<=4 else "拆子问题")
def accept(verified,score): return verified and score>=80
assert tier(1)=="直答" and tier(3)=="慢想" and tier(5)=="拆子问题"
assert accept(True,80) and not accept(True,79) and not accept(False,100)
print("PASS")
