# -*- coding: utf-8 -*-
"""零依赖自测：不联网、不读密钥。"""
import pathlib
p=pathlib.Path(__file__).parent/"SKILL.md"
t=p.read_text(encoding="utf-8")
for sec in ["用途一句话","适用输入","执行步骤","输出物","质量门禁/红线","应用点"]:
    assert sec in t, sec
assert "会话复用" in t
assert "name:" in t and "description:" in t
# 主题小校验函数用例
def merge_tasks(tasks):
    from collections import defaultdict
    d=defaultdict(list)
    for site,t in tasks: d[site].append(t)
    return dict(d)
assert merge_tasks([('a',1),('a',2),('b',3)])=={'a':[1,2],'b':[3]}
print("PASS kele_innov_172_browser_session_reuse")
