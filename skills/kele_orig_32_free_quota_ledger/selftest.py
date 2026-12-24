#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""免费额度台账 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
skill = (HERE / "SKILL.md").read_text(encoding="utf-8")

# 1) 结构校验：用途/输入/步骤/输出/红线齐全
for sec in ["## 用途", "## 输入", "## 步骤", "## 输出", "## 红线"]:
    assert sec in skill, f"缺少章节 {sec}"

# 2) 红线三句齐全
for phrase in ["只走合法官方免费渠道", "不用泄露密钥/中转站/多账号", "Cohere类非商用不进客户单"]:
    assert phrase in skill, f"红线缺少：{phrase}"

# 3) 无真实密钥校验：技能文件不得含疑似密钥明文
secret_pats = [r"sk-[A-Za-z0-9]{16,}", r"AKIA[A-Z0-9]{16}",
               r"ghp_[A-Za-z0-9]{20,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
               r"(?i)(api[_-]?key|secret|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}"]
for p in secret_pats:
    assert not re.search(p, skill), f"疑似密钥明文命中：{p[:20]}"

# 4) 小逻辑断言（本技能核心规则）
def summarize(rows, today_day):
    counts = {"active": 0, "pending": 0, "paused": 0}
    expiring = []
    for r in rows:
        counts[r["status"]] += 1
        if r["status"] == "active" and 0 <= r["expire_day"] - today_day <= 7:
            expiring.append(r["name"])
    return counts, expiring

rows = [{"name": "甲", "status": "active", "expire_day": 105},
        {"name": "乙", "status": "active", "expire_day": 200},
        {"name": "丙", "status": "pending", "expire_day": 999},
        {"name": "丁", "status": "paused", "expire_day": 101}]
counts, expiring = summarize(rows, 100)
assert counts == {"active": 2, "pending": 1, "paused": 1}
assert expiring == ["甲"]  # paused 的丁不进到期预警
assert sum(counts.values()) == len(rows)

print("PASS 32 免费额度台账")
