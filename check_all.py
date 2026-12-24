#!/usr/bin/env python3
"""全库检查：frontmatter/名称一致/必需章节/自测存在。用法 python3 check_all.py"""
import pathlib,re,sys
root=pathlib.Path(__file__).parent/"skills"
dirs=sorted([d for d in root.iterdir() if d.is_dir()])
errors=[]
for d in dirs:
    p=d/"SKILL.md"
    if not p.exists(): errors.append(f"{d.name}: 缺SKILL.md"); continue
    t=p.read_text(errors="ignore")
    m=re.match(r"---\n(.*?)\n---",t,re.S)
    if not m: errors.append(f"{d.name}: 缺frontmatter"); continue
    fm=m.group(1)
    nm=re.search(r"^name:\s*(.+)$",fm,re.M); ds=re.search(r"^description:\s*(.+)$",fm,re.M)
    if not nm or nm.group(1).strip()!=d.name: errors.append(f"{d.name}: name不一致")
    if not ds or len(ds.group(1).strip())<4: errors.append(f"{d.name}: description缺失")
    if not (d/"selftest.py").exists(): errors.append(f"{d.name}: 缺selftest.py")
print(f"技能目录 {len(dirs)} 个，错误 {len(errors)} 个")
for e in errors: print(e)
sys.exit(1 if errors else 0)
