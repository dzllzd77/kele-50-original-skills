import pathlib,re,sys
p=pathlib.Path(__file__).parent/"SKILL.md"; t=p.read_text()
for s in ["## 用途","## 输入","## 步骤","## 输出","## 红线","连接应用"]:
 assert s in t, s
assert not re.search(r"(sk-[A-Za-z0-9]{16,}|api[_-]?key\s*[:=]\s*\S+)",t,re.I)
print("PASS",p.parent.name)
