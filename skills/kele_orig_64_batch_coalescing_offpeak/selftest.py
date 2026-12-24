#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批处理合并与离峰调度 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
skill = (HERE / "SKILL.md").read_text(encoding="utf-8")

for sec in ["## 用途", "## 输入", "## 步骤", "## 输出", "## 红线"]:
    assert sec in skill, f"缺少章节 {sec}"

for phrase in ["只走合法官方免费渠道", "不用泄露密钥/中转站/多账号", "Cohere类非商用不进客户单"]:
    assert phrase in skill, f"红线缺少：{phrase}"

secret_pats = [r"sk-[A-Za-z0-9]{16,}", r"AKIA[A-Z0-9]{16}",
               r"ghp_[A-Za-z0-9]{20,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
               r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}"]
for p in secret_pats:
    assert not re.search(p, skill), f"疑似密钥明文命中：{p[:20]}"

# 小逻辑：急缓分流 + 池内去重 + 单批上限拆批
def schedule(tasks, batch_cap):
    direct = [t for t in tasks if t["urgent"]]
    pool, seen = [], set()
    for t in tasks:
        if t["urgent"] or t["key"] in seen:
            continue
        seen.add(t["key"])
        pool.append(t)
    batches, cur, size = [], [], 0
    for t in pool:
        if size + t["size"] > batch_cap and cur:
            batches.append(cur); cur, size = [], 0
        cur.append(t["key"]); size += t["size"]
    if cur:
        batches.append(cur)
    return [t["key"] for t in direct], batches

tasks = [{"key": "a", "urgent": True, "size": 100},
         {"key": "b", "urgent": False, "size": 400},
         {"key": "b", "urgent": False, "size": 400},   # 重复，只跑一份
         {"key": "c", "urgent": False, "size": 400},
         {"key": "d", "urgent": False, "size": 400}]
direct, batches = schedule(tasks, 1000)
assert direct == ["a"]                  # 紧急不攒批
assert batches == [["b", "c"], ["d"]]   # 去重后按上限拆批
assert sum(len(b) for b in batches) == 3

print("PASS 64 批处理合并与离峰调度")
