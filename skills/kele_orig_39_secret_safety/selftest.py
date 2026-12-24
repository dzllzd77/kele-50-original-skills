#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""密钥安全 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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
import re
PATTERNS = [r"sk-[A-Za-z0-9]{16,}", r"AKIA[A-Z0-9]{16}",
            r"ghp_[A-Za-z0-9]{20,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----"]
def scan(text):
    hits = []
    for p in PATTERNS:
        if re.search(p, text):
            hits.append(p[:12])
    return hits

assert scan("正常文案：试单66元，平台担保交易。") == []
assert len(scan("key is sk-" + "a" * 24)) == 1
assert len(scan("-----BEGIN RSA PRIVATE KEY-----")) == 1
assert scan("环境变量名 DASHSCOPE_API_KEY 由连接器注入") == []

print("PASS 39 密钥安全")
