import glob,json,os,re,sys
def w(s):return re.findall(r'[^\W_]+',s)
def n(s):return dict.fromkeys(x for x in w(s) if x[0].isupper() and x!='I')
def l(s):return ' '.join(w(s)).lower()
if len(sys.argv)>2:i,o=sys.argv[1:3]
else:
 i=glob.glob(os.getenv('MAKEFUN_INPUT_DIR','/input')+'/*.in')[0]
 o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+i.rsplit('/',1)[-1][:-2]+'out'
d=json.load(open(i,encoding='utf-8'));h=d['history'];m=d['message'];t={x.lower() for x in w(m) if len(x)>2};r={};p=''
for s in h:
 a,b=s.split(': ',1)
 if a=='companion':p=b
 elif t&{x.lower() for x in w(b) if len(x)>2}:r.update(n(b))
a='yay wonderful delighted celebrate glad sunshine;sorry hug comfort gentle tissues heart;rest nap cozy recharge cheer pillow;breathe steady safe calm slowly grounded;vent unfair fuming rant frustrating steam;thrilling buzzing woohoo eager ecstatic hype;company together friend beside alone visit;game puzzle adventure explore riddle quest'.split(';')['happy sad tired anxious angry excited lonely bored'.split().index(d['mood'])].split()
s=sum(map(ord,m))+len(h);f='oh sweet'.split()
r=' '.join([d['name']+',',a[s%6],*r,f[s//6%2]])
if l(r)==l(p):r+=' oh'
q=n(m);open(o,'w',encoding='utf-8').write(json.dumps({'reply':r,'remember':[' '.join(q)] if q else []},ensure_ascii=False)+'\n')
