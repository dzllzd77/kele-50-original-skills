#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""线路健康监控 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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
def health(results):
    # results: list of (ok, latency_s)
    if not results:
        return "未知"
    rate = sum(1 for ok, _ in results if ok) / len(results)
    lats = sorted(l for ok, l in results if ok)
    med = lats[len(lats) // 2] if lats else 999
    streak = 0
    for ok, _ in reversed(results):
        if ok:
            break
        streak += 1
    if streak >= 3 or rate < 0.6:
        return "红-熔断"
    if rate < 0.9 or med > 30:
        return "黄-观察"
    return "绿-可用"

assert health([]) == "未知"
assert health([(True, 5)] * 10) == "绿-可用"
assert health([(True, 40)] * 10) == "黄-观察"
assert health([(True, 5)] * 7 + [(False, 0)] * 3) == "红-熔断"
assert health([(True, 5), (False, 0)] * 5) == "红-熔断"

print("PASS 40 线路健康监控")
