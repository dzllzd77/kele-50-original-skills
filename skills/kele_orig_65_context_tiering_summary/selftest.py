#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""会话上下文分层滚动摘要 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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

# 小逻辑：分层打标（钉住清单永不进冷层）+ 组装预算先砍温层
def tier(seg, current_round):
    if seg["pinned"]:
        return "钉住"
    if seg["done"] and current_round - seg["round"] > 10:
        return "冷"
    if current_round - seg["round"] <= 3:
        return "热"
    return "温"

segs = [{"round": 1, "done": True, "pinned": True},
        {"round": 2, "done": True, "pinned": False},
        {"round": 15, "done": False, "pinned": False},
        {"round": 19, "done": False, "pinned": False}]
assert [tier(s, 20) for s in segs] == ["钉住", "冷", "温", "热"]

def assemble(pinned, hot, summary, warm_frags, budget):
    total = pinned + hot + summary
    kept = []
    for f in warm_frags:            # 温层片段逐个加，超预算就停
        if total + f > budget:
            break
        kept.append(f); total += f
    return kept, total

kept, total = assemble(200, 800, 300, [400, 400, 400], 2000)
assert kept == [400] and total == 1700   # 钉住/热/摘要不动，只砍温层

print("PASS 65 会话上下文分层滚动摘要")
