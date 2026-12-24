#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""模型评估门禁 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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
def gate(accuracy, fmt_rate, latency_s, redline_fail, commercial_ok):
    if redline_fail:
        return "不通过"
    if accuracy < 0.8 or fmt_rate < 0.9 or latency_s > 60:
        return "观察"
    return "客户可用" if commercial_ok else "内部备用"

assert gate(0.9, 0.95, 20, False, True) == "客户可用"
assert gate(0.9, 0.95, 20, False, False) == "内部备用"
assert gate(0.99, 1.0, 5, True, True) == "不通过"
assert gate(0.7, 0.95, 20, False, True) == "观察"
assert gate(0.9, 0.95, 90, False, True) == "观察"

print("PASS 36 模型评估门禁")
