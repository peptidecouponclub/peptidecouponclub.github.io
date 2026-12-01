import os,re,shutil
S='newsite';D='newsite_preview'
shutil.rmtree(D,ignore_errors=True);shutil.copytree(S,D)
for r,_,fs in os.walk(D):
    for f in fs:
        if f.endswith('.html'):
            p=os.path.join(r,f);t=open(p,encoding='utf8').read()
            t=re.sub(r'(href|src)="/([^"/][^"]*)"',lambda m:f'{m.group(1)}="{m.group(2)}"',t)
            t=t.replace('href="/"','href="index.html"')
            t=re.sub(r'<meta name="robots" content="[^"]*">','<meta name="robots" content="noindex">',t)
            open(p,'w',encoding='utf8').write(t)
