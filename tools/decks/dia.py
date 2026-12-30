"""Small diagram kit for the lesson decks. Canvas is 10 x 8 units; chain calls: F('title').box(...).arr(...)."""
import re, math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Arc, Polygon, Rectangle, Ellipse
import numpy as np
C=dict(n='#1F3060',t='#148A86',m='#8A1C3C',o='#F0702E',g='#6B7280',y='#F2B230',b='#2F6FDE',l='#DDE6F7',k='#111827',w='#FFFFFF')
def T(s): return re.sub(r'_(\{[^}]*\}|[A-Za-z0-9½]+)',lambda m:r'$_{\mathrm{%s}}$'%m[1].strip('{}').replace(' ',r'\ '),s)
class F:
    def __init__(s,title='',h=8):
        s.fig,s.ax=plt.subplots(figsize=(5.4,5.4*h/10));s.ax.set_xlim(0,10);s.ax.set_ylim(0,h);s.ax.set_aspect('equal');s.ax.axis('off');s.h=h
        if title:s.ax.text(5,h-.35,T(title),ha='center',va='center',fontsize=13,fontweight='bold',color=C['n'])
    def box(s,x,y,w,h,t='',c='n',fs=11):
        s.ax.add_patch(Rectangle((x,y),w,h,fc=C[c],ec=C['n'],lw=1.2));s.ax.text(x+w/2,y+h/2,T(t),ha='center',va='center',color='white' if c not in 'lyw' else C['n'],fontsize=fs,fontweight='bold');return s
    def circ(s,x,y,r,t='',c='n',fs=11,fill=True):
        s.ax.add_patch(Circle((x,y),r,fc=C[c] if fill else 'none',ec=C[c] if not fill else C['n'],lw=1.6,zorder=3));
        if t:s.ax.text(x,y,T(t),ha='center',va='center',color='white' if fill and c not in 'lyw' else C['n'],fontsize=fs,fontweight='bold',zorder=4)
        return s
    def arr(s,x1,y1,x2,y2,t='',c='t',off=(0,.4),lw=2.4,fs=11,st='-|>'):
        s.ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle=st,color=C[c],lw=lw,mutation_scale=16,shrinkA=0,shrinkB=0),zorder=5)
        if t:s.ax.text((x1+x2)/2+off[0],(y1+y2)/2+off[1],T(t),ha='center',va='center',fontsize=fs,color=C[c],fontweight='bold',zorder=6)
        return s
    def tip(s,x1,y1,x2,y2,t,c='t',off=(0,.4),fs=11,lw=2.4):
        s.arr(x1,y1,x2,y2,'',c,lw=lw);s.ax.text(x2+off[0],y2+off[1],T(t),ha='center',va='center',fontsize=fs,color=C[c],fontweight='bold');return s
    def dim(s,x1,x2,y,t,c='n'): return s.arr(x1,y,x2,y,t,c,off=(0,-.4),lw=1.5,st='<|-|>')
    def vdim(s,x,y1,y2,t,c='n',o=.75): return s.arr(x,y1,x,y2,t,c,off=(o,0),lw=1.5,st='<|-|>')
    def ln(s,pts,c='n',lw=2,ls='-'):
        x,y=zip(*pts);s.ax.plot(x,y,color=C[c],lw=lw,ls=ls,solid_capstyle='round',zorder=2);return s
    def tx(s,x,y,t,c='n',fs=11,b=True,ha='center'):
        s.ax.text(x,y,T(t),ha=ha,va='center',fontsize=fs,color=C[c],fontweight='bold' if b else 'normal',zorder=7);return s
    def gnd(s,y,x1=.4,x2=9.6): return s.ln([(x1,y),(x2,y)],'g',3)
    def poly(s,pts,c='l',a=1): s.ax.add_patch(Polygon(pts,fc=C[c],ec=C['n'],lw=1.5,alpha=a));return s
    def arc(s,x,y,r,a1,a2,t='',c='o',ls='-'):
        s.ax.add_patch(Arc((x,y),2*r,2*r,theta1=a1,theta2=a2,color=C[c],lw=2,ls=ls,zorder=3.5))
        if t:
            a=math.radians((a1+a2)/2);s.ax.text(x+(r+.5)*math.cos(a),y+(r+.45)*math.sin(a),T(t),ha='center',va='center',color=C[c],fontsize=11,fontweight='bold')
        return s
    def ell(s,x,y,w,h,c='n',ls='-'): s.ax.add_patch(Ellipse((x,y),w,h,fc='none',ec=C[c],lw=1.8,ls=ls,zorder=3.5));return s
    def fn(s,f,x1,x2,c='t',lw=2.4,ls='-'):
        x=np.linspace(x1,x2,400);s.ax.plot(x,[f(v) for v in x],color=C[c],lw=lw,ls=ls);return s
    def spring(s,x1,x2,y,c='g',n=9):
        x=np.linspace(x1,x2,2*n+2);yy=[y]+[y+(.35 if i%2 else -.35) for i in range(2*n)]+[y];s.ax.plot(x,yy,color=C[c],lw=2);return s
    def vspring(s,x,y1,y2,c='g',n=8):
        y=np.linspace(y1,y2,2*n+2);xx=[x]+[x+(.35 if i%2 else -.35) for i in range(2*n)]+[x];s.ax.plot(xx,y,color=C[c],lw=2);return s
    def lens(s,x,y,h,c='b'):
        s.ax.add_patch(Ellipse((x,y),.55,h,fc='#BFD6FF',ec=C[c],lw=1.6,alpha=.8,zorder=2));return s
    def res(s,x,y,t,v=False,c='t'):
        w,h=(.7,1.5) if v else (1.5,.7);s.ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc='white',ec=C[c],lw=2,zorder=4))
        if v:s.ax.text(x+.55,y,T(t),ha='left',va='center',fontsize=11,color=C[c],fontweight='bold')
        else:s.ax.text(x,y+.7,T(t),ha='center',va='center',fontsize=11,color=C[c],fontweight='bold')
        return s
    def cell(s,x,y,t):
        s.ax.add_patch(Rectangle((x-.5,y-.16),1,.32,fc='white',ec='none',zorder=3));s.ax.plot([x-.5,x+.5],[y+.16]*2,color=C['m'],lw=2.4,zorder=4);s.ax.plot([x-.25,x+.25],[y-.16]*2,color=C['m'],lw=4.5,zorder=4)
        s.ax.text(x-.65,y,T(t),ha='right',va='center',fontsize=11,color=C['m'],fontweight='bold');return s
    def crosses(s,x1,x2,y1,y2,n=5,m=4,t='×'):
        for x in np.linspace(x1,x2,n):
            for y in np.linspace(y1,y2,m):s.ax.text(x,y,t,ha='center',va='center',color='#8FA3CC',fontsize=13)
        return s
    def save(s,p): s.fig.savefig(p,dpi=170,bbox_inches='tight',pad_inches=.05,facecolor='white');plt.close(s.fig)
class G(F):
    """graph: G(title,xlabel,ylabel,[(xs,ys,color,label)],fill=[(xs,ys,color,text,tx,ty)],pts=[(x,y,text)])"""
    def __init__(s,title,xl,yl,ser,fill=(),pts=(),xlim=None,ylim=None,notick=False,note='',logx=False):
        s.fig,s.ax=plt.subplots(figsize=(5.4,4.4));a=s.ax
        if logx:a.set_xscale('log')
        for f in fill:
            a.fill_between(f[0],f[1],color=C[f[2]],alpha=.25);
            if len(f)>3:a.text(f[4],f[5],T(f[3]),ha='center',va='center',fontsize=11,fontweight='bold',color=C[f[2]])
        for z in ser:
            a.plot(z[0],z[1],color=C[z[2]],lw=2.6,label=T(z[3]) if len(z)>3 and z[3] else None,ls=z[4] if len(z)>4 else '-')
        for q in pts:
            x,y,t=q[:3];o,al={'L':((-8,6),'right'),'B':((8,-14),'left'),'U':((0,16),'center')}.get(q[3] if len(q)>3 else '',((6,7),'left'));a.plot([x],[y],'o',color=C['m'],ms=7);a.annotate(T(t),(x,y),xytext=o,ha=al,textcoords='offset points',fontsize=10.5,fontweight='bold',color=C['m'])
        if any(len(z)>3 and z[3] for z in ser):a.legend(fontsize=10,frameon=False)
        a.set_title(T(title),fontsize=13,fontweight='bold',color=C['n'],pad=10);a.set_xlabel(T(xl),fontsize=11);a.set_ylabel(T(yl),fontsize=11)
        if xlim:a.set_xlim(*xlim)
        if ylim:a.set_ylim(*ylim)
        if notick:a.set_xticks([]);a.set_yticks([])
        a.grid(alpha=.25);a.spines[['top','right']].set_visible(False)
        if note:s.fig.text(.5,-.07,T(note),ha='center',fontsize=11,color=C['t'],fontweight='bold')
def X(f,a,b,n=300): x=np.linspace(a,b,n);return x,np.array([f(v) for v in x])
class B(F):
    """bars: B(title,ylabel,[(label,value,color)])"""
    def __init__(s,title,yl,bars,fmt='{:g}',note=''):
        s.fig,s.ax=plt.subplots(figsize=(5.4,4.4));a=s.ax;v=[b[1] for b in bars];r=a.bar([T(b[0]) for b in bars],v,color=[C[b[2]] for b in bars],width=.55)
        for q,b in zip(r,bars):a.text(q.get_x()+q.get_width()/2,q.get_height(),b[3] if len(b)>3 else fmt.format(b[1]),ha='center',va='bottom',fontsize=11,fontweight='bold',color=C['n'])
        a.set_title(T(title),fontsize=13,fontweight='bold',color=C['n'],pad=12);a.set_ylabel(T(yl),fontsize=11);a.spines[['top','right']].set_visible(False);a.margins(y=.14)
        if note:s.fig.text(.5,-.07,T(note),ha='center',fontsize=11,color=C['t'],fontweight='bold')
def series(cell,rs,title='',cur=''):
    f=F(title);f.ln([(2,1.5),(2,6),(8.5,6),(8.5,1.5),(2,1.5)]);n=len(rs)
    for i,r in enumerate(rs):f.res(2+6.5*(i+1)/(n+1),6,r)
    f.cell(2,3.7,cell)
    if cur:f.arr(6,1.5,4,1.5,cur,'o',off=(0,.45))
    return f
def parallel(cell,rs,title='',ser=None):
    f=F(title);n=len(rs);xs=[4+4.6*i/(max(n-1,1)) for i in range(n)]
    f.ln([(1.9,1.5),(1.9,6),(xs[-1],6),(xs[-1],1.5),(1.9,1.5)])
    for x,r in zip(xs,rs):f.ln([(x,1.5),(x,6)]);f.res(x,3.7,r,v=True)
    f.cell(1.9,3.7,cell)
    if ser:f.res(2.95,6,ser)
    return f
