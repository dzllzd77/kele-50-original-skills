#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""语义缓存 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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
def cache_decide(sim, same_vars, expired, commercial, from_noncommercial):
    if expired:
        return "miss_expired"
    if commercial and from_noncommercial:
        return "miss_isolation"
    if sim >= 0.92 and same_vars:
        return "hit"
    return "miss"

assert cache_decide(0.95, True, False, False, False) == "hit"
assert cache_decide(0.95, False, False, False, False) == "miss"
assert cache_decide(0.99, True, True, False, False) == "miss_expired"
assert cache_decide(0.99, True, False, True, True) == "miss_isolation"
assert cache_decide(0.80, True, False, False, False) == "miss"

print("PASS 35 语义缓存")
