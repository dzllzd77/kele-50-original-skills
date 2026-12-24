#!/usr/bin/env python3
"""一句话找技能：python3 system/dispatch.py "客户要宣传片报价" """
import json,sys,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
idx=json.load(open(os.path.join(ROOT,'index.json'),encoding='utf-8'))
LINES={'赚钱接单':['接单','客户','报价','宣传片','闲鱼','PPT','简历优化','商家'],
'抖音做片':['抖音','视频','钩子','分镜','口播','封面','字幕'],
'求职投递':['求职','简历','面试','投递','招聘','offer'],
'部署省额度':['模型','额度','部署','路由','限流','浏览器','密钥']}
def dispatch(q):
 line=max(LINES,key=lambda k:sum(w in q for w in LINES[k]))
 words=[w for v in LINES.values() for w in v if w in q]
 scored=sorted(idx,key=lambda e:-(sum(w in e['title']+e['description'] for w in words)+(3 if e['tier'] in('核心重构','精选真技能') else 0)))
 return line,[e for e in scored if sum(w in e['title']+e['description'] for w in words)>0][:8]
if __name__=='__main__':
 q=' '.join(sys.argv[1:]) or '客户要宣传片接单报价'
 line,hits=dispatch(q); print('线路:',line)
 for e in hits: print(f"{e['n']:4} [{e['tier']}] {e['title']} -> {e['path']}")
 print('门禁: 付费/保证金先停; 密钥只进安全存储; 不编造; 重要任务人工复核')
