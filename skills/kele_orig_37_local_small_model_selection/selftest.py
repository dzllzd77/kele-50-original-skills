#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""本地小模型选型 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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
def fits(params_b, bytes_per_param, ctx_kv_gb, ram_gb):
    need = params_b * bytes_per_param + ctx_kv_gb
    return need <= ram_gb * 0.8

# 0.6B 量化约 0.5 字节/参 + 上下文缓存 0.3G，在 4G 机器上可跑
assert fits(0.6, 0.5, 0.3, 4) is True
# 7B 半精度约 2 字节/参 = 14G，4G 机器淘汰
assert fits(7, 2, 0.5, 4) is False
# 1.7B 量化 + 0.5G 缓存，4G 可跑
assert fits(1.7, 0.5, 0.5, 4) is True
# 边界：恰好八成可跑，超一点淘汰
assert fits(3.2, 1, 0, 4) is True
assert fits(3.3, 1, 0, 4) is False

print("PASS 37 本地小模型选型")
