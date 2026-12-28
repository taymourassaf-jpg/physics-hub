import random
from math import *
g=9.8
def N(x,s=3):
    v=float(f"{x:.{s}g}")
    if v==int(v) and abs(v)<1e6: return str(int(v))
    return ('%g'%v) if (1e-3<=abs(v)<1e6) else '%.*e'%(s-1,v)
class U:
    def __init__(s,uid,seed):
        s.uid=uid;s.r=random.Random(seed);s.mcq=[];s.frq=[]
    def mc(s,t,right,wrongs,ex,dok):
        opts=[right]
        for w in wrongs:
            if w not in opts: opts.append(w)
        assert len(opts)==4,(t,opts)
        s.r.shuffle(opts)
        s.mcq.append({"id":f"m{len(s.mcq)+1}","t":t,"o":opts,"c":opts.index(right),"ex":ex,"dok":dok})
    def mn(s,t,val,wrongvals,unit,ex,dok):
        f=(lambda x:f"${x:.2f}") if unit=="$" else (lambda x:f"{N(x)} {unit}".strip())
        R=f(val);W=[]
        for w in wrongvals:
            if val and abs(w-val)<=0.06*abs(val): continue
            k=f(w)
            if k!=R and k not in W: W.append(k)
        m=1.5
        while len(W)<3:
            k=f(val*m)
            if k!=R and k not in W: W.append(k)
            m+=0.7
        s.mc(t,R,W[:3],ex,dok)
    def fr(s,t,dok,parts):
        P=[]
        for j,p in enumerate(parts):
            if p[0]=='n': P.append({"id":"abcd"[j],"t":p[1],"kind":"num","a":N(p[2]),"u":p[3],"ex":p[4]})
            else: P.append({"id":"abcd"[j],"t":p[1],"kind":"text","a":"","u":"","ex":p[2]})
        s.frq.append({"id":f"f{len(s.frq)+1}","t":t,"dok":dok,"parts":P})
    def out(s):
        assert len(s.mcq)==40 and len(s.frq)==40,(s.uid,len(s.mcq),len(s.frq))
        return {"mcq":s.mcq,"frq":s.frq}
n_=lambda t,v,u,ex:('n',t,v,u,ex)
x_=lambda t,ex:('x',t,ex)
