"""Segunda passada do design novo no painel: ícones da marca no menu, cores de apoio da paleta, logo."""
import re, os, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); H = os.path.join(R, 'public')
p = os.path.join(H, 'admin.html'); s = open(p).read()
if 'BICON' in s: raise SystemExit('já aplicado')
ic = {}
for n in ['sacola','quentinho','garfo','espaguete','tomate','moto','manjericao','queijo','farfalle','penne','fusilli','bebida']:
    t = open(os.path.join(R, 'diretriz/icones/svg', n + '.svg')).read()
    ic[n] = re.search(r'<svg[^>]*>(.*)</svg>', t, re.S).group(1).replace('#6E2430', 'currentColor').replace('#FBF7F2', 'var(--cut,#FFFBF0)')
MAP = {"pedidos":"sacola","cozinha":"quentinho","pdv":"garfo","cardapio":"espaguete","estoque":"tomate","entregas":"moto",
       "area":"manjericao","caixa":"queijo","clientes":"farfalle","relatorios":"penne","app":"fusilli","config":"bebida"}
js = 'const BICON=' + json.dumps({k: ic[v] for k, v in MAP.items()}) + ';\n'
s = s.replace('const NAV=[', js + 'const NAV=[', 1)
s = s.replace('<span aria-hidden="true">${i}</span>${t}', '<svg class="ni" viewBox="0 0 64 64" aria-hidden="true">${BICON[k]||""}</svg>${t}')
# cores de apoio dentro da paleta
for a, b in [('#2f7d4f', '#2F6B3F'), ('#3c6fb6', '#6B4A50'), ('#8a4fb0', '#9E5A3C'), ('#c25a8a', '#7A3B47')]:
    s = re.sub(re.escape(a), b, s, flags=re.I)
s = s.replace('</style>', '''
nav .ni{width:22px;height:22px;flex:none;color:var(--accent);--cut:var(--card)}
nav button:hover .ni{--cut:var(--soft)}
nav button.on .ni{color:var(--accent);--cut:var(--fg)}
.logo{display:inline-block!important}
.logo small{margin-left:10px}
</style>''', 1)
open(p, 'w').write(s); print('ok')
