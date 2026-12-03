"""Aplica o design novo Bella (dez/2026) ao painel e à central.
Roda uma vez sobre o HTML antigo; mantém a lógica intacta."""
import re, sys, os
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public')
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap">'
SOFT = '0 1px 2px rgba(63,18,29,.06),0 8px 20px -12px rgba(63,18,29,.22)'

def common(s):
    s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2\?[^"]*">', FONTS, s)
    # cores fixas antigas -> paleta nova
    for a, b in [('#233b2b', '#3F121D'), ('#d8432f', '#F03C22'), ('#fbf3e4', '#F7F1E1'), ('#fffaf0', '#FFFBF0'),
                 ('#f2c14e', '#BEE3EA'), ('#f1e5cf', '#EFE6D2'), ('#efe4cf', '#EFE6D2'), ('#f4ead6', '#EFE6D2'),
                 ('rgba(35,59,43,', 'rgba(63,18,29,'), ('#d99a1e', '#B8301B')]:
        s = re.sub(re.escape(a), b, s, flags=re.I)
    # tipografia
    s = re.sub(r'font-family:\s*"Shrikhand"(,\s*cursive)?', 'font-family:"Hanken Grotesk",sans-serif;font-weight:600;letter-spacing:-.02em', s)
    s = s.replace('"Nunito"', '"Inter"').replace('"Figtree"', '"Inter"')
    s = re.sub(r'font-weight:\s*(800|900)', 'font-weight:600', s)
    # bordas grossas e sombras duras -> linha fina e sombra suave vinho
    s = re.sub(r'border:2px solid var\(--ink\)', 'border:1px solid var(--line)', s)
    s = re.sub(r'border:2px solid #3F121D', 'border:1px solid var(--line)', s)
    s = re.sub(r'box-shadow:\s*-?\d+px -?\d+px 0 var\(--shadow\)', 'box-shadow:' + SOFT, s)
    s = re.sub(r'box-shadow:\s*\d+px \d+px 0 #3F121D', 'box-shadow:' + SOFT, s)
    s = re.sub(r'transform:translate\(\d+px,\s*\d+px\)', 'transform:scale(.97)', s)
    s = re.sub(r'transform:rotate\(-?\d+deg\);?', '', s)
    # texto branco sobre tomate -> vinho (contraste)
    s = re.sub(r'(background:var\(--accent\);color:)#fff\b', r'\1var(--fg)', s)
    return s

def admin():
    p = os.path.join(H, 'admin.html'); s = open(p).read()
    if 'design-bella-2026' in s: print('admin já aplicado'); return
    s = common(s)
    s = re.sub(r':root\{--bg:[^}]*\}', ':root{--bg:#F7F1E1;--card:#FFFBF0;--soft:#EFE6D2;--fg:#3F121D;--ink:#3F121D;--on-ink:#F7F1E1;--shadow:rgba(63,18,29,.2);--accent:#F03C22;--accent-text:#B8301B;--on-accent:#3F121D;--ice:#BEE3EA;--mustard:#BEE3EA;--muted:#6B4A50;--line:#D9CDB8;--ok:#2F6B3F;--map-bg:#EFE6D2;--map-st:#FFFBF0;--map-av:#ffffff;--map-park:#DCE0CC;--map-water:#BEE3EA;--map-lbl:rgba(63,18,29,.42);color-scheme:light}', s, count=1)
    extra = '''
/* design-bella-2026: ajustes finais do design novo */
body{font-size:14.5px;-webkit-font-smoothing:antialiased}
h1,h2,h3,.t,.num{font-family:"Hanken Grotesk",sans-serif;font-weight:600;letter-spacing:-.02em}
.band{display:none}
.top{border-bottom:1px solid var(--line);background:rgba(247,241,225,.82);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px)}
.logo{display:inline-flex;align-items:center;gap:8px;color:var(--fg)!important;font-weight:700!important;letter-spacing:-.03em}
.logo .dot{color:var(--accent)}
.logo small{font-family:"Inter",sans-serif;font-weight:600;color:var(--muted);letter-spacing:.12em}
.t,.num,.sec-t{color:var(--fg)!important}
.t::after{content:".";color:var(--accent)}
.btn{border-radius:7px;min-height:40px;transition:transform .12s,background .15s}
.btn:active{transform:scale(.94)!important;box-shadow:none}
.btn.pri,.btn.red,.btn.go{background:var(--accent);color:var(--fg);border-color:var(--accent)}
.seg{border:1px solid var(--line)}
.seg button.on{background:var(--fg);color:var(--bg)}
.pill{border:1px solid var(--line)}
nav{border-right:1px solid var(--line)!important}
nav a.on,nav button.on{background:var(--fg);color:var(--bg)}
input,select,textarea{border-radius:7px}
input:focus,select:focus,textarea:focus{outline:2px solid var(--accent);outline-offset:1px}
.av{border:0!important}
.pc em{border-color:var(--card)}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
'''
    s = s.replace('</style>', extra + '</style>', 1)
    # logo: nome + ponto tomate
    s = s.replace('<span class="logo">${esc(window.LOJA_NOME||"Bella")}<small>', '<span class="logo">${esc(window.LOJA_NOME||"Bella")}<span class="dot">.</span><small>')
    s = s.replace('<span class="logo" style="font-size:40px">${esc(window.LOJA_NOME||"Bella")}</span>', '<span class="logo" style="font-size:44px">${esc(window.LOJA_NOME||"Bella")}<span class="dot">.</span></span>')
    open(p, 'w').write(s); print('admin ok')

def central():
    p = os.path.join(H, 'central.html'); s = open(p).read()
    if 'design-bella-2026' in s: print('central já aplicado'); return
    s = common(s)
    s = re.sub(r':root\{--bg:[^}]*\}', ':root{--bg:#F7F1E1;--card:#FFFBF0;--ink:#3F121D;--mut:#6B4A50;--line:#D9CDB8;--acc:#F03C22;--ok:#2F6B3F;--warn:#B8301B}', s, count=1)
    s = s.replace('font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif', 'font:15px/1.5 "Inter",system-ui,sans-serif')
    s = s.replace('<head>', '<head>\n' + FONTS, 1) if FONTS not in s else s
    s = s.replace('</style>', '''
/* design-bella-2026 */
h1,h2,h3{font-family:"Hanken Grotesk",sans-serif;font-weight:600;letter-spacing:-.02em}
h1::after{content:".";color:var(--acc)}
.links a{color:#B8301B}
button.pri{color:var(--ink)!important}
button,.btn{border-radius:7px;min-height:40px;transition:transform .12s}button:active{transform:scale(.94)}
input:focus{outline:2px solid var(--acc);outline-offset:1px}
</style>''', 1)
    open(p, 'w').write(s); print('central ok')

admin(); central()
