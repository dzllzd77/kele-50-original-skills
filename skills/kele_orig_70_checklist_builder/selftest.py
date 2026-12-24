"""Selftest for kele_orig_70_checklist_builder: 章节/红线检查 + 清单依赖排序断言。"""
import pathlib, re

here = pathlib.Path(__file__).parent
text = (here / "SKILL.md").read_text(encoding="utf-8")
for sec in ["用途", "输入", "步骤", "输出", "红线"]:
    assert sec in text, f"missing section {sec}"
assert "不编造" in text and "不外传" in text
assert not re.search(r"(sk-[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{16}|-----BEGIN)", text), "secret-like content"

def topo_sort(steps):
    """steps: [(名称, [依赖...])]，返回满足依赖的执行顺序；有环抛 ValueError。"""
    order, done, visiting = [], set(), set()
    deps = dict(steps)

    def visit(name):
        if name in done:
            return
        if name in visiting:
            raise ValueError(f"依赖成环: {name}")
        visiting.add(name)
        for d in deps.get(name, []):
            visit(d)
        visiting.discard(name)
        done.add(name)
        order.append(name)

    for name, _ in steps:
        visit(name)
    return order

steps = [("发布", ["确认闸", "成片"]), ("成片", ["素材"]), ("素材", []), ("确认闸", ["成片"])]
order = topo_sort(steps)
assert order.index("素材") < order.index("成片") < order.index("发布")
assert order.index("确认闸") < order.index("发布")
try:
    topo_sort([("甲", ["乙"]), ("乙", ["甲"])])
    raise AssertionError("成环未报错")
except ValueError:
    pass
print("PASS kele_orig_70_checklist_builder")
