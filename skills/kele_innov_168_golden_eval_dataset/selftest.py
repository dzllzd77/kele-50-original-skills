# -*- coding: utf-8 -*-
"""零依赖自测：不联网、不读密钥。"""
import pathlib
p=pathlib.Path(__file__).parent/"SKILL.md"
t=p.read_text(encoding="utf-8")
for sec in ["用途一句话","适用输入","执行步骤","输出物","质量门禁/红线","应用点"]:
    assert sec in t, sec
assert "黄金评估集" in t
assert "name:" in t and "description:" in t
# 主题小校验函数用例
def pass_rate(scores,th=80):
    return sum(s>=th for s in scores)/len(scores)
assert pass_rate([90,70,85])==2/3
print("PASS kele_innov_168_golden_eval_dataset")
