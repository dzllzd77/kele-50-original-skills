# -*- coding: utf-8 -*-
"""零依赖自测：不联网、不读密钥。"""
import pathlib
p=pathlib.Path(__file__).parent/"SKILL.md"
t=p.read_text(encoding="utf-8")
for sec in ["用途一句话","适用输入","执行步骤","输出物","质量门禁/红线","应用点"]:
    assert sec in t, sec
assert "降级链" in t
assert "name:" in t and "description:" in t
# 主题小校验函数用例
def pick_chain(routes):
    return [r for r in routes if r[1]][:3]
assert pick_chain([('a',True),('b',False),('c',True),('d',True)])==[('a',True),('c',True),('d',True)]
print("PASS kele_innov_161_tiered_fallback_chain")
