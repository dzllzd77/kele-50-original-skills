#!/usr/bin/env python3
"""分层相似度审计:默认层高相似>0.85在--strict下失败,归档层只报数。
用法: python3 similarity_audit.py [--strict] (在仓库根目录运行,读index.json的tier/load)"""
import json,pathlib,re,sys,collections
ROOT=pathlib.Path(__file__).parent
items=json.loads((ROOT/"index.json").read_text())
tier={i['name']:i.get('tier','?') for i in items}; load={i['name']:i.get('load','?') for i in items}
BOILER=["学GitHub优秀项目","不照抄","中文原创转化","小切片先交一版可核对成果","交付附证据","未完成与卡点如实标注","付费签约发布收款先本人确认","密钥只走安全入口","只用合法官方渠道","评分门禁","连接整体"]
def norm(t):
 t=re.sub(r"^---.*?---","",t,flags=re.S)
 for b in BOILER:t=t.replace(b,"")
 return re.sub(r"\s+","",t)
names=[];grams=[]
for d in sorted((ROOT/"skills").iterdir()):
 if d.is_dir() and (d/"SKILL.md").exists():
  t=norm((d/"SKILL.md").read_text(errors="ignore"));names.append(d.name);grams.append({t[i:i+3] for i in range(len(t)-2)})
vocab={};bits=[]
for g in grams:
 b=0
 for x in g:
  vocab.setdefault(x,len(vocab));b|=1<<vocab[x]
 bits.append(b)
cnt=collections.Counter();default_hi=0;total=0
for i in range(len(names)):
 for j in range(i+1,len(names)):
  inter=(bits[i]&bits[j]).bit_count();union=len(grams[i])+len(grams[j])-inter;sim=inter/union if union else 0
  if sim>0.85:
   total+=1;cnt[tuple(sorted([tier.get(names[i],'?'),tier.get(names[j],'?')]))]+=1
   if load.get(names[i])=="default" and load.get(names[j])=="default":default_hi+=1
print(f"技能{len(names)} 高相似对{total} 默认层高相似{default_hi}")
for k,v in cnt.most_common():print(k,v)
if "--strict" in sys.argv and default_hi:print("FAIL 默认层高相似");sys.exit(1)
print("PASS" if "--strict" in sys.argv else "报告完成")
