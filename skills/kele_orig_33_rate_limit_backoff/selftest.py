#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""限流退避 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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
def decide(status, attempt, retry_after=None):
    if status in (401, 403):
        return ("stop_check", 0)
    if status == 429:
        if attempt >= 2:
            return ("switch_lane", 0)
        wait = retry_after if retry_after else min(60, 2 ** attempt * 5)
        return ("backoff", wait)
    if 500 <= status < 600 and attempt < 2:
        return ("backoff", min(30, 2 ** attempt * 3))
    return ("fix_request", 0)

assert decide(429, 0, retry_after=45) == ("backoff", 45)
assert decide(429, 1) == ("backoff", 10)
assert decide(429, 2) == ("switch_lane", 0)
assert decide(403, 0) == ("stop_check", 0)
assert decide(503, 0) == ("backoff", 3)
assert decide(400, 0) == ("fix_request", 0)

print("PASS 33 限流退避")
