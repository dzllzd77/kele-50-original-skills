#!/usr/bin/env python3
"""行为样例测试（端到端输入→期望输出，含边界案例）。
覆盖范围（仅以下6个技能的文档约定，不代表全库1000个）：
  kele_orig_01 报价防亏 / kele_orig_21 岗位匹配评分(75/55分档) /
  kele_innov_202 澄清门禁(保证金拦截) / kele_innov_204 证据验收 /
  kele_innov_210 发布门禁 / kele_orig_39 密钥轮换(文档约定)
说明：技能本体是Markdown指导文本、无可调用实现；本脚本用与文档规则一致的
参考实现验证约定本身自洽，并核对关键阈值确实写在对应SKILL.md中。
这证明的是"示例逻辑层"，不证明模型在真实任务中的效果。"""
import pathlib
SK = pathlib.Path(__file__).parent / "skills"
def doc(name): return (SK / name / "SKILL.md").read_text(encoding="utf-8")
cases = 0
def check(cond, label):
    global cases; cases += 1
    assert cond, label

# 01 报价防亏：底价=工时*小时价+成本+风险预留；低于底价须缩范围/升档/不接
assert "底价" in doc("kele_orig_01_quote_loss_guard")
def quote_verdict(price, hours, rate, cost, risk):
    floor = hours * rate + cost + risk
    return ("可接" if price >= floor else "缩范围或不接", floor)
check(quote_verdict(66, 2, 30, 0, 6) == ("可接", 66), "01 恰达底价可接")
check(quote_verdict(66, 4, 30, 10, 10)[0] == "缩范围或不接", "01 低于底价拦截")
check(quote_verdict(0, 1, 30, 0, 0)[0] == "缩范围或不接", "01 零报价拦截")

# 21 岗位评分：硬门槛不过=跳过；>=75先投，55-74备投，<55跳过（边界75/74/55/54）
d21 = doc("kele_orig_21_job_match_score")
assert "75" in d21 and "55" in d21
def job_tier(hard_ok, scores):
    if not hard_ok: return "跳过(硬门槛)"
    total = sum(scores)
    return "先投" if total >= 75 else ("备投" if total >= 55 else "跳过")
check(job_tier(False, [25, 25, 25, 25]) == "跳过(硬门槛)", "21 硬门槛优先于高分")
check(job_tier(True, [20, 20, 20, 15]) == "先投", "21 边界75先投")
check(job_tier(True, [20, 20, 20, 14]) == "备投", "21 边界74备投")
check(job_tier(True, [15, 15, 15, 10]) == "备投", "21 边界55备投")
check(job_tier(True, [15, 15, 15, 9]) == "跳过", "21 边界54跳过")

# 202 澄清门禁：保证金类拦截，价格截止必问，无关默认
assert "保证金" in doc("kele_innov_202_grill_clarify_gate")
BLOCK = ["保证金", "入会费", "垫付", "绑卡", "签约"]
HIGH = ["价格", "截止", "付款", "素材", "页数"]
def classify(q):
    if any(k in q for k in BLOCK): return "block"
    if any(k in q for k in HIGH): return "must_ask"
    return "default"
check(classify("要交保证金吗") == "block", "202 保证金拦截")
check(classify("截止时间") == "must_ask", "202 截止必问")
check(classify("喜欢蓝色吗") == "default", "202 无关默认")

# 204 证据验收：缺证据=未完成
def verdict(evidence, need):
    missing = [n for n in need if n not in evidence]
    return {"done": not missing, "missing": missing}
check(verdict({"file"}, ["file", "test"])["missing"] == ["test"], "204 缺证据标未完成")
check(verdict({"file", "test"}, ["file", "test"])["done"], "204 证据齐全通过")

# 210 发布门禁：四门禁缺一不发布
def can_ship(done): return all(s in done for s in ["spec", "slice", "verify", "audit"])
check(can_ship({"spec", "slice", "verify", "audit"}), "210 四门禁齐可发布")
check(not can_ship({"spec", "slice", "verify"}), "210 缺审计不发布")

# 39 密钥：聊天暴露即轮换
def key_action(exposed_in_chat): return "rotate" if exposed_in_chat else "keep"
check(key_action(True) == "rotate" and key_action(False) == "keep", "39 暴露轮换")

print(f"case_tests {cases}/{cases} PASS（覆盖6个技能的文档约定，示例逻辑层）")
