#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""重试防重复计费与断点续跑 自测：无密钥校验 + 小逻辑断言。离线运行，不调用任何外部服务。"""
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

# 小逻辑：失败分类处置 + 幂等防重 + 成本闸门 + 断点续跑
def disposition(err):
    return {"解析失败": "本地修复", "超时": "先查状态",
            "限流": "退避等待", "内容不合格": "降级重生成"}[err]
assert disposition("解析失败") == "本地修复"   # 能本地修的不重调
assert disposition("超时") == "先查状态"       # 不盲目重发重复计费

done_keys = {"task-1", "task-2"}
def should_run(key):
    return key not in done_keys               # 幂等：已完成跳过
assert should_run("task-3") and not should_run("task-1")

def gate(spent, next_cost, cap):
    return spent + next_cost <= cap           # 触顶停机汇报
assert gate(800, 200, 1000) and not gate(900, 200, 1000)

segments = [1, 2, 3, 4, 5]
finished = {1, 2, 3}
assert [s for s in segments if s not in finished] == [4, 5]  # 只补未完成段

print("PASS 66 重试防重复计费与断点续跑")
