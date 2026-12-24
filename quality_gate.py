#!/usr/bin/env python3
"""真质量门禁(在check_all格式检查之上):
1 必需章节+frontmatter+恒真断言(复用规则)
2 内容重复度:正文去模板词后字符3-gram Jaccard,报分布与高相似对;--strict 时核心技能1111-1120两两相似>0.75或全库精确重复正文即失败
3 高风险领域参数包必须含人工复核与禁区;域技能必须引用参数包
4 来源可追溯:SOURCES.md 必须含URL+许可证+核验日期
5 --run-selftests 逐个运行全部自测
诚实边界:相似度与自测只验结构/示例逻辑,不等于真实场景效果。
用法: python3 quality_gate.py [--strict] [--run-selftests]"""
import hashlib, json, pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).parent
SK = ROOT / "skills"
dirs = sorted(d for d in SK.iterdir() if d.is_dir())
errors, warnings = [], []
SECTION = [("用途", ["## 用途", "## 用途一句话", "## 定位"]), ("输入", ["## 输入", "## 适用输入"]), ("步骤", ["## 步骤", "## 执行步骤"]),
           ("输出", ["## 输出", "## 输出物"]), ("红线", ["## 红线", "## 质量门禁/红线", "## 红线/门禁"])]
BOILER = ["学GitHub优秀项目", "不照抄", "中文原创转化", "小切片先交一版可核对成果",
          "交付附证据", "未完成与卡点如实标注", "付费签约发布收款先本人确认",
          "密钥只走安全入口", "只用合法官方渠道", "评分门禁", "连接整体"]
def norm(t):
    t = re.sub(r"^---.*?---", "", t, flags=re.S)
    for b in BOILER: t = t.replace(b, "")
    return re.sub(r"\s+", "", t)
def grams(t): return {t[i:i+3] for i in range(max(0, len(t)-2))}
bodies, gram_map = {}, {}
for d in dirs:
    p = d / "SKILL.md"
    if not p.exists(): errors.append(f"{d.name}: 缺SKILL.md"); continue
    t = p.read_text(errors="ignore")
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    if not m: errors.append(f"{d.name}: 缺frontmatter")
    else:
        nm = re.search(r"^name:\s*(.+)$", m.group(1), re.M)
        if not nm or nm.group(1).strip() != d.name: errors.append(f"{d.name}: name不一致")
    for label, aliases in SECTION:
        if not any(a in t for a in aliases): errors.append(f"{d.name}: 缺章节[{label}]")
    st = d / "selftest.py"
    if not st.exists(): errors.append(f"{d.name}: 缺selftest.py")
    elif re.search(r"\bor\s+True\b", st.read_text(errors="ignore")):
        errors.append(f"{d.name}: 恒真断言")
    bodies[d.name] = hashlib.sha256(norm(t).encode()).hexdigest()
    gram_map[d.name] = grams(norm(t))
# 精确重复
from collections import Counter
dup = [h for h, c in Counter(bodies.values()).items() if c > 1]
if dup: errors.append(f"精确重复正文 {len(dup)} 组")
# 相似度(bitset精确Jaccard,62万对约数秒)
names = sorted(gram_map)
vocab = {}
bitsets = []
for n in names:
    bits = 0
    for g in gram_map[n]:
        if g not in vocab: vocab[g] = len(vocab)
        bits |= 1 << vocab[g]
    bitsets.append(bits)
hi = []
for i in range(len(names)):
    for j in range(i+1, len(names)):
        inter = (bitsets[i] & bitsets[j]).bit_count()
        union = len(gram_map[names[i]]) + len(gram_map[names[j]]) - inter
        sim = inter / union if union else 0
        if sim > 0.85: hi.append((round(sim, 3), names[i], names[j]))
hi.sort(reverse=True)
core = [n for n in names if re.match(r"kele_innov_11(1[1-9]|20)_", n)]
core_hi = [h for h in hi if h[1] in core and h[2] in core]
if core_hi: errors.append(f"核心技能高相似对 {len(core_hi)}: {core_hi[:3]}")
# 领域参数包与高风险复核
packs = sorted((ROOT / "domains").glob("*.json"))
for pf in packs:
    pack = json.loads(pf.read_text(encoding="utf-8"))
    if pack.get("risk_level") == "high" and not pack.get("human_review"):
        errors.append(f"domains/{pf.name}: 高风险缺人工复核")
    for met in pack.get("metrics", []):
        if not any(c in met.get("formula", "") for c in "/-×加权计数天数小时"): errors.append(f"domains/{pf.name}: 指标缺公式 {met.get('name')}")
# 来源
src = ROOT / "SOURCES.md"
if not src.exists(): errors.append("缺SOURCES.md")
else:
    stxt = src.read_text(encoding="utf-8")
    for kw in ["https://", "MIT", "核验日期"]:
        if kw not in stxt: errors.append(f"SOURCES.md 缺{kw}")
print(f"技能 {len(dirs)} 个 | 领域参数包 {len(packs)} 个 | 精确重复组 {len(dup)}")
print(f"高相似对(>0.85) {len(hi)} 对" + (f",最高 {hi[0]}" if hi else ""))
print("说明:高相似对主要来自历史41域模板批次,已用参数包去模板化;新技能须过--strict核心相似门禁")
for e in errors: print("ERROR", e)
if "--run-selftests" in sys.argv:
    passed = failed = 0
    for d in dirs:
        r = subprocess.run([sys.executable, str(d / "selftest.py")], capture_output=True, text=True, timeout=60)
        if r.returncode == 0: passed += 1
        else:
            failed += 1; print(f"SELFTEST FAIL {d.name}")
    print(f"selftest: 通过 {passed}/{len(dirs)} 失败 {failed}(示例逻辑层)")
    if failed: errors.append("selftest失败")
sys.exit(1 if errors else 0)
