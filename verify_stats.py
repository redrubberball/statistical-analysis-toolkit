"""Developer validation: run with Python, SciPy and Node.js installed."""
import json,subprocess,math
from scipy import stats
from pathlib import Path
root=Path(__file__).parent
cases=[]
for mode in ['ci','ht']:
 for method,a,b in [('prop',dict(n=400,x=240),None),('props',dict(n=100,x=60),dict(n=120,x=48)),('mean',dict(n=25,mean=34.6,sd=9.5),None),('paired',dict(n=18,mean=2.2,sd=4.7),None),('means',dict(n=25,mean=34.6,sd=8),dict(n=40,mean=30,sd=12))]:
  for variance in (['welch','pooled','min'] if method=='means' else ['welch']):
   for tail in (['two','left','right'] if mode=='ht' else ['two']):
    cases.append(dict(method=method,mode=mode,a=a,b=b,variance=variance,tail=tail,nullValue=.5 if method=='prop' else 0,alpha=.05,level=.95))
cases.append(dict(method='corr',mode='ht',a=dict(n=30,r=.45),tail='two'))
js="const S=require('./stats.js');let a="+json.dumps(cases)+";console.log(JSON.stringify(a.map(c=>S.infer(c))));"
results=json.loads(subprocess.check_output(['node','-e',js],cwd=root))
checks=0
def eq(a,b):
 global checks
 assert math.isclose(a,b,rel_tol=1e-8,abs_tol=1e-10),(a,b)
 checks+=1
for c,r in zip(cases,results):
 a,b,m=c['a'],c.get('b'),c['method']; ci=c['mode']=='ci'; df=None; null=c.get('nullValue',0)
 if m=='prop':
  est=a['x']/a['n']; p=est if ci else null; se=math.sqrt(p*(1-p)/a['n'])
 elif m=='props':
  p,q=a['x']/a['n'],b['x']/b['n']; est=p-q
  if not ci:p=q=(a['x']+b['x'])/(a['n']+b['n'])
  se=math.sqrt(p*(1-p)/a['n']+q*(1-q)/b['n'])
 elif m=='corr':
  est=a['r'];df=a['n']-2;se=math.sqrt((1-est**2)/df)
 elif m=='means':
  est=a['mean']-b['mean']; n,k=a['n'],b['n']; u,v=a['sd']**2/n,b['sd']**2/k
  if c['variance']=='pooled':
   df=n+k-2;se=math.sqrt(((n-1)*a['sd']**2+(k-1)*b['sd']**2)/df*(1/n+1/k))
  else: se=math.sqrt(u+v);df=min(n-1,k-1) if c['variance']=='min' else (u+v)**2/(u*u/(n-1)+v*v/(k-1))
 else:est=a['mean'];se=a['sd']/math.sqrt(a['n']);df=a['n']-1
 dist=stats.norm if df is None else stats.t(df)
 eq(r['estimate'],est);eq(r['se'],se)
 if df is not None:eq(r['df'],df)
 if ci:
  crit=dist.ppf(.975);eq(r['critical'],crit);eq(r['lo'],est-crit*se);eq(r['hi'],est+crit*se)
 else:
  z=(est-null)/se;eq(r['stat'],z);tail=c['tail'];p=2*dist.sf(abs(z)) if tail=='two' else dist.sf(z) if tail=='right' else dist.cdf(z);eq(r['p'],p);eq(r['crit'],dist.ppf(.975 if tail=='two' else .95))
t=[[233,81],[109,468]];r=json.loads(subprocess.check_output(['node','-e',f"console.log(JSON.stringify(require('./stats.js').chi({json.dumps(t)})))"],cwd=root));z,p,df,_=stats.chi2_contingency(t,correction=False);eq(r['stat'],z);eq(r['p'],p);eq(r['df'],df)
print(f'PASS: {len(cases)+1} inference cases; {checks} numerical comparisons with SciPy')
