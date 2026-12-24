import subprocess,sys
for q in ['客户要宣传片报价','抖音钩子分镜','面试简历投递','模型额度路由']:
 r=subprocess.run([sys.executable,'system/dispatch.py',q],capture_output=True,text=True)
 assert r.returncode==0 and '线路:' in r.stdout and 'skills/' in r.stdout,q
print('PASS 4/4')
