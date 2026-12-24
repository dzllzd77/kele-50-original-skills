# -*- coding: utf-8 -*-
"""零依赖自测：不联网、不读密钥。"""
import pathlib
p=pathlib.Path(__file__).parent/"SKILL.md"
t=p.read_text(encoding="utf-8")
for sec in ["用途一句话","适用输入","执行步骤","输出物","质量门禁/红线","应用点"]:
    assert sec in t, sec
assert "流式早停" in t
assert "name:" in t and "description:" in t
# 主题小校验函数用例
def should_stop(text,need):
    return all(k in text for k in need)
assert should_stop('钩子结尾',['钩子','结尾'])
print("PASS kele_innov_165_streaming_early_stop")
