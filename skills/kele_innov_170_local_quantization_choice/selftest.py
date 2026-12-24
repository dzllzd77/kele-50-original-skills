# -*- coding: utf-8 -*-
"""零依赖自测：不联网、不读密钥。"""
import pathlib
p=pathlib.Path(__file__).parent/"SKILL.md"
t=p.read_text(encoding="utf-8")
for sec in ["用途一句话","适用输入","执行步骤","输出物","质量门禁/红线","应用点"]:
    assert sec in t, sec
assert "量化选型" in t
assert "name:" in t and "description:" in t
# 主题小校验函数用例
def fits(model_gb,ram_gb):
    return model_gb<=ram_gb*0.7
assert fits(2.8,4) and not fits(3,4)
print("PASS kele_innov_170_local_quantization_choice")
