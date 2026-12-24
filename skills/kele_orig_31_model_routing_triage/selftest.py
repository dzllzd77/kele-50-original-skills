#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""模型路由分诊 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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
def route(task_type, commercial, complexity):
    tiers = {"reason": "推理档", "long": "长文档", "chinese": "中文档",
             "fast": "快速免费档", "multi": "多模态档", "script": "本地脚本零额度"}
    tier = tiers.get(task_type, "快速免费档")
    lanes = 1 if complexity == "simple" else (2 if complexity == "medium" else 3)
    allow_noncommercial = not commercial
    if task_type == "script":
        lanes = 1
    return {"tier": tier, "lanes": lanes, "allow_noncommercial": allow_noncommercial}

assert route("fast", False, "simple") == {"tier": "快速免费档", "lanes": 1, "allow_noncommercial": True}
assert route("reason", True, "complex")["allow_noncommercial"] is False
assert route("reason", True, "complex")["lanes"] == 3
assert route("script", True, "complex")["tier"] == "本地脚本零额度"
assert route("unknown", False, "medium")["lanes"] == 2

print("PASS 31 模型路由分诊")
