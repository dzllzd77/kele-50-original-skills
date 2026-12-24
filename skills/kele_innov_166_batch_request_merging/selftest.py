# -*- coding: utf-8 -*-
"""零依赖自测：不联网、不读密钥。"""
import pathlib
p=pathlib.Path(__file__).parent/"SKILL.md"
t=p.read_text(encoding="utf-8")
for sec in ["用途一句话","适用输入","执行步骤","输出物","质量门禁/红线","应用点"]:
    assert sec in t, sec
assert "批处理合并" in t
assert "name:" in t and "description:" in t
# 主题小校验函数用例
def batches(items,n):
    return [items[i:i+n] for i in range(0,len(items),n)]
assert batches([1,2,3,4,5],2)==[[1,2],[3,4],[5]]
print("PASS kele_innov_166_batch_request_merging")
