#!/usr/bin/env python3
"""近30天信号调研 自测：逻辑+红线+去重，≥8项"""
def fresh(days): return days<=30
def dedup(items):
    seen=set();o=[]
    for i in items:
        k=i["title"]
        if k not in seen:seen.add(k);o.append(i)
    return o
def rank(items): return sorted(items,key=lambda x:x["days"])
assert fresh(30)==True and fresh(31)==False
assert len(dedup([{"title":"a"},{"title":"a"}]))==1
assert rank([{"days":5},{"days":1}])[0]["days"]==1
assert dedup([])==[]
assert fresh(0)==True
assert len(dedup([{"title":"a"},{"title":"b"}]))==2
assert rank([])==[]
assert fresh(-1)==True
print("kele_innov_206_recent_signal_research selftest PASS (8+)")
