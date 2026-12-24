# -*- coding: utf-8 -*-
"""零依赖自测：不联网、不读密钥。"""
import pathlib
p=pathlib.Path(__file__).parent/"SKILL.md"
t=p.read_text(encoding="utf-8")
for sec in ["用途一句话","适用输入","执行步骤","输出物","质量门禁/红线","应用点"]:
    assert sec in t, sec
assert "推理调优" in t
assert "name:" in t and "description:" in t
# 主题小校验函数用例
def best_thread(results):
    return max(results,key=lambda x:x[1])[0]
assert best_thread([(1,30),(2,28),(4,20)])==1
print("PASS kele_innov_171_local_inference_tuning")
