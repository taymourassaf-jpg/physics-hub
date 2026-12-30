"""pptxgenjs repeats <a:pPr> before every run, which drops bullets on mixed-format paragraphs. Keep only the first one."""
import sys,zipfile,re,os
for f in sys.argv[1:]:
    t=f+'.tmp'
    with zipfile.ZipFile(f) as i,zipfile.ZipFile(t,'w',zipfile.ZIP_DEFLATED) as o:
        for n in i.infolist():
            d=i.read(n)
            if re.match(r'ppt/slides/slide\d+\.xml$',n.filename):
                def para(m):
                    c=[0]
                    def k(x):
                        c[0]+=1;return x[0] if c[0]==1 else ''
                    return re.sub(r'<a:pPr\b[^>]*?/>|<a:pPr\b.*?</a:pPr>',k,m[0],flags=re.S)
                d=re.sub(r'<a:p>.*?</a:p>',para,d.decode(),flags=re.S).encode()
            o.writestr(n,d)
    os.replace(t,f)
