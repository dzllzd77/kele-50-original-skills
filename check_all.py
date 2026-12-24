#!/usr/bin/env python3
"""全库检查:frontmatter/name一致/自测存在/编号去重"""
import pathlib,re,sys,collections
root=pathlib.Path(__file__).parent/"skills"
dirs=sorted(d for d in root.iterdir() if d.is_dir())
errors=[]; nums=[]
for d in dirs:
    p=d/"SKILL.md"
    if not p.exists(): errors.append(f"{d.name}:缺SKILL.md"); continue
    t=p.read_text(errors="ignore")
    m=re.match(r"---\n(.*?)\n---",t,re.S)
    if not m: errors.append(f"{d.name}:缺frontmatter"); continue
    nm=re.search(r"^name:\s*(.+)$",m.group(1),re.M)
    if not nm or nm.group(1).strip()!=d.name: errors.append(f"{d.name}:name不一致")
    if not (d/"selftest.py").exists(): errors.append(f"{d.name}:缺selftest.py")
    mm=re.search(r"_(\d{3})_",d.name)
    if mm: nums.append(int(mm.group(1)))
dup=[n for n,c in collections.Counter(nums).items() if c>1]
if dup: errors.append(f"编号重复:{dup}")
print(f"本批技能目录 {len(dirs)} 个,错误 {len(errors)} 个")
for e in errors: print(e)
sys.exit(1 if errors else 0)
