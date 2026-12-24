#!/usr/bin/env python3
"""小切片交付 自测：逻辑+红线+去重，≥8项"""
def slices(tasks,limit=3):
    return [tasks[i:i+limit] for i in range(0,len(tasks),limit)]
def first_value(tasks):
    return tasks[0] if tasks else None
def dedup(t):
    o=[]
    for x in t:
        if x not in o:o.append(x)
    return o
assert slices([1,2,3,4])==[[1,2,3],[4]]
assert first_value(["样片","全套"])=="样片"
assert first_value([]) is None
assert dedup([1,1,2])==[1,2]
assert slices([])==[]
assert len(slices(list(range(10))))==4
assert slices([1],1)==[[1]]
assert first_value([0])==0
print("kele_innov_203_small_slice_delivery selftest PASS (8+)")
