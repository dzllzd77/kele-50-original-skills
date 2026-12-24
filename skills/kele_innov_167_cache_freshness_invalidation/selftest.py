# -*- coding: utf-8 -*-
"""零依赖自测：不联网、不读密钥。"""
import pathlib
p=pathlib.Path(__file__).parent/"SKILL.md"
t=p.read_text(encoding="utf-8")
for sec in ["用途一句话","适用输入","执行步骤","输出物","质量门禁/红线","应用点"]:
    assert sec in t, sec
assert "缓存失效" in t
assert "name:" in t and "description:" in t
# 主题小校验函数用例
def fresh(age,ttl):
    return age<ttl
assert fresh(10,60) and not fresh(60,60)
print("PASS kele_innov_167_cache_freshness_invalidation")
