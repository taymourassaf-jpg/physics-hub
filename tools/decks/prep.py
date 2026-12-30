"""content/c*.py + studyguides.json + seed.sql -> work/data.json and work/img/*.png. Usage: python3 prep.py WORKDIR [unit ids]"""
import sys,os,re,json,glob,warnings;warnings.filterwarnings('ignore')
here=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[here,here+'/content']
W=sys.argv[1];only=sys.argv[2:];os.makedirs(W+'/img',exist_ok=True);os.makedirs(W+'/out',exist_ok=True)
root=here+'/../..';sg=json.load(open(root+'/studyguides.json'))
seed={m[1]:json.loads(m[2].replace("''","'")) for m in re.finditer(r"^\s*\('([\w-]+)', '(.*)'(?:::jsonb)?\)[,;]?\s*(?:on conflict.*)?$",open(root+'/supabase/seed.sql').read(),re.M)}
C={}
for f in sorted(glob.glob(here+'/content/c*.py')):C.update(__import__(os.path.basename(f)[:-3]).U)
out=[]
def sv(d,p):
    if d is None:return None
    d.save(p);im=__import__('matplotlib.image',fromlist=['x']).imread(p);return dict(p=p,r=im.shape[1]/im.shape[0])
for k,c in C.items():
    if only and k not in only:continue
    g,u=sg[k],seed[k]
    eqs=[e.strip() for p in u['lesson'].split('\n\n') if p.startswith('= ') for e in re.split(r' {2}· {2}',p[2:]) if e.strip()]
    seen=[];[seen.append(e) for e in eqs if e not in seen]
    im=lambda n,d:sv(d,f'{W}/img/{k}-{n}.png')
    out.append(dict(id=k,title=u['title'],blurb=u['blurb'],tracks=u['tracks'],goals=g['goals'],key=g['key'],terms=g['terms'],sym=g['sym'],how=g['how'],real=g['real'],mistakes=g['mistakes'],test=g['test'],eqs=seen+c.get('eq',[]),
      dn=c['dn'],info=c['info'],ido=[dict(t=c['t1'],think=g['ex']['q'],steps=g['ex']['steps'],ans=g['ex']['ans'],img=im(1,c['d1'])),
      *[dict(t=c[i][0],think=c[i][1],steps=c[i][2],img=im(n,c[i][3])) for n,i in((2,'i2'),(3,'i3'))]],
      we=c['we'],wimg=im('w',c.get('wd')),you=c['you'],yimg=im('y',c.get('yd')),exit=c['ex']))
json.dump(out,open(W+'/data.json','w'),ensure_ascii=False);print(len(out),'units')
