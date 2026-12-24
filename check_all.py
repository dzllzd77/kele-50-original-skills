#!/usr/bin/env python3
"""全库格式检查（只证明格式，不证明真实效果）。
默认检查：frontmatter、name与目录一致、description、必需章节（别名兼容）、selftest.py存在、无恒真断言(or True)。
加 --run-selftests 时逐个运行全部 selftest.py 并汇总通过数（证明示例逻辑可运行，仍不等于真实场景效果）。
用法: python3 check_all.py [--run-selftests]"""
import pathlib, re, subprocess, sys
root = pathlib.Path(__file__).parent / "skills"
dirs = sorted(d for d in root.iterdir() if d.is_dir())
SECTION_GROUPS = [
    ("用途", ["## 用途", "## 用途一句话", "## 定位"]),
    ("输入", ["## 输入", "## 适用输入"]),
    ("步骤", ["## 步骤", "## 执行步骤"]),
    ("输出", ["## 输出", "## 输出物"]),
    ("红线", ["## 红线", "## 质量门禁/红线", "## 红线/门禁"]),
]
errors = []
for d in dirs:
    p = d / "SKILL.md"
    if not p.exists():
        errors.append(f"{d.name}: 缺SKILL.md"); continue
    t = p.read_text(errors="ignore")
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    if not m:
        errors.append(f"{d.name}: 缺frontmatter"); continue
    fm = m.group(1)
    nm = re.search(r"^name:\s*(.+)$", fm, re.M)
    ds = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not nm or nm.group(1).strip() != d.name:
        errors.append(f"{d.name}: name不一致")
    if not ds or len(ds.group(1).strip()) < 4:
        errors.append(f"{d.name}: description缺失")
    for label, aliases in SECTION_GROUPS:
        if not any(a in t for a in aliases):
            errors.append(f"{d.name}: 缺必需章节[{label}]")
    st = d / "selftest.py"
    if not st.exists():
        errors.append(f"{d.name}: 缺selftest.py")
    elif re.search(r"\bor\s+True\b", st.read_text(errors="ignore")):
        errors.append(f"{d.name}: selftest含恒真断言(or True)")
print(f"技能目录 {len(dirs)} 个，格式错误 {len(errors)} 个")
for e in errors:
    print(e)
if "--run-selftests" in sys.argv:
    passed = failed = 0
    for d in dirs:
        r = subprocess.run([sys.executable, str(d / "selftest.py")],
                           capture_output=True, text=True, timeout=60)
        if r.returncode == 0:
            passed += 1
        else:
            failed += 1
            print(f"SELFTEST FAIL {d.name}: {(r.stderr or r.stdout).strip()[-200:]}")
    print(f"selftest运行: 通过 {passed}/{len(dirs)}，失败 {failed}（示例逻辑层，非真实效果）")
    if failed:
        sys.exit(1)
sys.exit(1 if errors else 0)
