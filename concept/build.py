import re,base64,mimetypes,os
here=os.path.dirname(os.path.abspath(__file__))
h=open(os.path.join(here,'src/index.html'),encoding='utf-8').read()
def rep(m):
    p=m.group(1);f=os.path.join(here,'src',p);mt='image/svg+xml' if p.endswith('.svg') else mimetypes.guess_type(p)[0]
    return 'src="data:%s;base64,%s"'%(mt,base64.b64encode(open(f,'rb').read()).decode())
h,n=re.subn(r'src="(assets/[^"]+)"',rep,h)
open(os.path.join(here,'index.html'),'w',encoding='utf-8').write(h)
print(n,'images inlined ->',os.path.getsize(os.path.join(here,'index.html'))//1024,'KB')
