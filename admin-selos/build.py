import re, json, base64, os
H = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(H, '..', 'diretriz')
font = base64.b64encode(open(os.path.join(H, 'hanken.woff2'), 'rb').read()).decode()
icons = {}
for f in sorted(os.listdir(os.path.join(D, 'icones/svg'))):
    s = open(os.path.join(D, 'icones/svg', f)).read()
    icons[f[:-4]] = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1).replace('#6E2430', '{INK}').replace('#FBF7F2', '{CUT}')
L = open(os.path.join(D, 'logo-final/logo-principal.svg')).read()
P = re.findall(r'<path[^>]*/>', L)
bmark = P[0].replace('<path', '<path fill="{INK}"', 1) + P[5].replace('fill="#6E2430"', 'fill="{DOT}"').replace('translate(2441.0,0)', 'translate(740.0,0)')
tpl = open(os.path.join(H, 'tpl.html')).read()
out = tpl.replace('__ICONS__', json.dumps(icons)).replace('__BMARK__', json.dumps(bmark)).replace('__FONT__', font)
open(os.path.join(H, 'index.html'), 'w').write(out)
print(len(out))
