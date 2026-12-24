#!/usr/bin/env python3
"""核心·报价防亏 专属自测"""
def floor_price(hours,rate,cost,risk): return hours*rate+cost+risk
def verdict(price,hours,rate,cost,risk):
    f=floor_price(hours,rate,cost,risk)
    return ("可接" if price>=f else "缩范围或不接",f)
assert verdict(66,2,30,0,6)==("可接",66)
assert verdict(65,2,30,0,6)[0]=="缩范围或不接"
assert verdict(0,1,30,0,0)[0]=="缩范围或不接"
assert floor_price(0,30,10,5)==15
print("PASS")
