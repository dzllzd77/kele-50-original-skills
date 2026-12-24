#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""输出词元预算守卫 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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

# 小逻辑：预算分档与分段计划
TIERS = {"简答": 300, "标准": 1200, "长文": 3000}

def plan(tier, estimated, single_cap):
    budget = min(TIERS[tier], single_cap)
    segments = -(-estimated // budget)  # 向上取整
    return budget, max(segments, 1)

assert plan("简答", 200, 4096) == (300, 1)
assert plan("长文", 7000, 4096) == (3000, 3)   # 超预算拆 3 段，不一次赌截断
assert plan("标准", 5000, 1000) == (1000, 5)   # 线路单次上限更低时以线路为准

# 截断只补尾：已生成部分不重生成
def patch_tokens(full, done):
    return max(full - done, 0)
assert patch_tokens(3000, 2600) == 400
assert patch_tokens(3000, 3000) == 0

print("PASS 63 输出词元预算守卫")
