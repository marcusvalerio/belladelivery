import json,re,os
D='../diretriz'
I={}
for f in os.listdir(f'{D}/icones/svg'):
  s=open(f'{D}/icones/svg/{f}').read()
  s=re.sub(r'<\?xml[^>]*>','',s).replace('#6E2430','currentColor').replace('#FBF7F2','var(--cut)')
  s=re.sub(r' width="64" height="64"',' class="ic"',s)
  I[f[:-4]]=s.strip()
def logo(f):
  s=re.sub(r'<\?xml[^>]*>','',open(f'{D}/logo-final/{f}').read())
  return s.replace('#2C2224','currentColor').replace('#6E2430','var(--dot)').strip()
t=open('tpl.html').read().replace('__ICONS__',json.dumps(I)).replace('__LOGO__',logo('logo-pequeno.svg')).replace('__LOGOF__',logo('logo-principal.svg'))
open('index.html','w').write(t)
