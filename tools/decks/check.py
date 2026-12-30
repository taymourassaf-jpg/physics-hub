"""Re-computes every purely numeric 'expression = value' step in the lesson content and lists those off by more than 3%."""
import re,sys,os,glob,math,warnings;warnings.filterwarnings('ignore')
h=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[h,h+'/content']
sup=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻','0123456789-')
def val(s):
    s=s.strip()
    s=re.sub(r'(?<=\d) (?=\d{3}(\D|$))','',s)
    s=re.sub(r'([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)',lambda m:'**('+m[1].translate(sup)+')',s)
    s=re.sub(r'(\d[\d.]*) × 10\*\*\((-?\d+)\)',r'(\1*10**(\2))',s)
    s=s.replace('½','0.5').replace('×','*').replace('÷','/').replace('−','-').replace('√','math.sqrt')
    s=re.sub(r'math.sqrt(\d[\d.]*)',r'math.sqrt(\1)',s);s=re.sub(r'(\d|\))\s*\(',r'\1*(',s);s=re.sub(r'(cos|sin|tan) (\d+)°',lambda m:str(getattr(math,m[1])(math.radians(float(m[2])))),s);s=re.sub(r'0\.5(\d)',r'0.5\1',s)
    s=s.replace('math.sqrt*(','math.sqrt(').replace('10**','10**')
    s=re.sub(r'\*\*\*\(','**(',s).replace('***(','**(')
    if not re.fullmatch(r'[\d.\s()*/+\-]*(?:math\.sqrt[\d.\s()*/+\-]*|e-?\d+)*',s) or not re.search(r'\d',s):return None
    try:return float(eval(s.replace('**(','**(')))
    except Exception:return None
n=bad=0
def walk(o):
    if isinstance(o,str):yield o
    elif isinstance(o,(list,tuple)):
        for x in o:yield from walk(x)
    elif isinstance(o,dict):
        for k,x in o.items():
            if k not in('d1','wd','yd'):yield from walk(x)
for f in sorted(glob.glob(h+'/content/c*.py')):
    for k,u in __import__(os.path.basename(f)[:-3]).U.items():
        for t in walk(u):
            for cl in re.split(r'[,;:]\s|\. |\bso\b|\band\b|\bis\b|≈',t):
                p=[re.sub(r'\s*(°C|°|%|[a-zA-ZΩµ]+[^\d=]*)$','',x.strip().rstrip('.')) for x in cl.split('=')]
                v=[val(x) for x in p]
                for i in range(len(v)-1):
                    a,b=v[i],v[i+1]
                    if a is None or b is None or not re.search('[×÷+−√(]',p[i]):continue
                    n+=1
                    r=abs(a-b)/(abs(b) or 1)
                    if r>.03 and not any(abs(a*10**e/b-1)<.03 for e in(2,3,-3,6,-6,9,-9) if b):bad+=1;print(k,'|',cl.strip(),'|',a,b)
print(n,'numeric steps checked,',bad,'to review')
