import re
L=open('../logo-final/logo-principal.svg').read()
P=re.findall(r'<path[^>]*/>',L)
def word(ink,dot,glyphs=None):
  ps=P if glyphs is None else glyphs
  out=[]
  for p in ps:
    out.append(p.replace('<path fill="#6E2430"','<path fill="'+dot+'"') if '6E2430' in p else p.replace('<path','<path fill="'+ink+'"',1))
  return '<g transform="scale(1,-1)">'+''.join(out)+'</g>'
def Bella(ink,dot,w,x=0,y=0):  # viewBox -10 -740 2754 770
  s=w/2754;return f'<g transform="translate({x},{y}) scale({s:.5f}) translate(10,740)">{word(ink,dot)}</g>'
# Be. : B(0) e(722) dot moved after e (e width ~ 560)
dot=P[5].replace('translate(2441.0,0)','translate(1300.0,0)')
def Be(ink,dt,w,x=0,y=0):
  s=w/1620;return f'<g transform="translate({x},{y}) scale({s:.5f}) translate(10,740)">{word(ink,dt,[P[0],P[1],dot])}</g>'
VN,TOM,ICE,OW,CR,KR='#3F121D','#F03C22','#BEE3EA','#F7F1E1','#FFFBF0','#C9A57A'
icons={n:re.search(r'<svg[^>]*>(.*)</svg>',open(f'../icones/svg/{n}.svg').read(),re.S).group(1) for n in ['espaguete','tomate','manjericao','garfo','queijo','farfalle']}
def ic(n,ink,bg,sz,x,y):return f'<g transform="translate({x},{y}) scale({sz/64})">'+icons[n].replace('#6E2430',ink).replace('#FBF7F2',bg)+'</g>'
SV=lambda w,h,b,lab:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{lab}">{b}</svg>'
F="font-family:'Hanken Grotesk',sans-serif"
out={}
# 1 ícone do app
out['icone-app']=SV(1024,1024,f'<rect width="1024" height="1024" rx="230" fill="{VN}"/>'+Bella(TOM,OW,820,102,425),'Ícone do app')
out['icone-app-claro']=SV(1024,1024,f'<rect width="1024" height="1024" rx="230" fill="{OW}"/>'+Bella(VN,TOM,820,102,425),'Ícone do app claro')
# 2 adesivo Be.
def ring(txt,col,r,cx,cy,fs):
  return f'<defs><path id="c{r}{col[1:]}" d="M{cx-r},{cy} a{r},{r} 0 1,1 {2*r},0 a{r},{r} 0 1,1 {-2*r},0"/></defs><text style="{F};font-weight:600;font-size:{fs}px;letter-spacing:.18em" fill="{col}"><textPath href="#c{r}{col[1:]}" startOffset="0" textLength="{6.2832*r-40:.0f}" lengthAdjust="spacing">{txt}</textPath></text>'
out['adesivo-be']=SV(800,800,f'<circle cx="400" cy="400" r="400" fill="{TOM}"/><circle cx="400" cy="400" r="370" fill="none" stroke="{VN}" stroke-width="4"/>'+ring('MASSA FRESCA · FEITA HOJE · MASSA FRESCA · FEITA HOJE · ',VN,318,400,400,40)+f'<circle cx="400" cy="400" r="250" fill="{VN}"/>'+Be(TOM,OW,330,240,315),'Adesivo Be.')
out['adesivo-be-vinho']=SV(800,800,f'<circle cx="400" cy="400" r="400" fill="{VN}"/>'+Be(TOM,ICE,520,150,265),'Adesivo Be. vinho')
out['adesivo-grazie']=SV(800,800,f'<circle cx="400" cy="400" r="400" fill="{ICE}"/><text x="400" y="430" text-anchor="middle" style="{F};font-weight:700;font-size:170px;letter-spacing:-.03em" fill="{VN}">Grazie<tspan fill="{TOM}">!</tspan></text><text x="400" y="530" text-anchor="middle" style="{F};font-weight:600;font-size:38px;letter-spacing:.14em" fill="{VN}">BUON APPETITO</text>'+ic('garfo',TOM,ICE,90,355,130),'Adesivo Grazie')
# 3 etiqueta lacre (sela a sacola dobrada)
def lacre(bg,ink,dt,tx,sub,name):
  w,h=1400,360
  b=f'<rect width="{w}" height="{h}" rx="28" fill="{bg}"/>'
  b+=f'<line x1="360" y1="24" x2="360" y2="{h-24}" stroke="{tx}" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/><line x1="1040" y1="24" x2="1040" y2="{h-24}" stroke="{tx}" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/>'
  b+=ic('espaguete',dt,bg,150,105,70)+f'<text x="180" y="290" text-anchor="middle" style="{F};font-weight:600;font-size:30px;letter-spacing:.16em" fill="{tx}">LACRADO</text>'
  b+=Bella(ink,dt,520,440,110)
  b+=f'<text x="700" y="300" text-anchor="middle" style="{F};font-weight:500;font-size:34px" fill="{sub}">Fechado na cozinha, aberto por você.</text>'
  b+=f'<text x="1220" y="140" text-anchor="middle" style="{F};font-weight:600;font-size:28px;letter-spacing:.14em" fill="{sub}">PEDIDO</text><text x="1220" y="215" text-anchor="middle" style="{F};font-weight:700;font-size:64px" fill="{tx}">#1042</text><text x="1220" y="275" text-anchor="middle" style="{F};font-weight:500;font-size:28px" fill="{sub}">19:42 · 03/12</text>'
  out[name]=SV(w,h,b,'Etiqueta lacre')
lacre(VN,TOM,OW,OW,ICE,'lacre-vinho')
lacre(TOM,VN,OW,VN,VN,'lacre-tomate')
# 4 estampa (papel de embrulho / fita)
b=f'<rect width="1200" height="800" fill="{OW}"/>'
names=['espaguete','tomate','manjericao','queijo','farfalle','garfo']
for r in range(5):
  for c in range(5):
    x=c*240+(120 if r%2 else 0)-40;y=r*170+20
    if (r+c)%2==0: b+=Bella(VN,TOM,190,x,y+40)
    else: b+=ic(names[(r*3+c)%6],TOM,OW,90,x+50,y+20)
out['estampa']=SV(1200,800,b,'Estampa')
for k,v in out.items(): open(f'{k}.svg','w').write(v)
cards=''.join(f'<figure><img src="{k}.svg" alt="{k}"><figcaption>{k}</figcaption></figure>' for k in out)
open('index.html','w').write(f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bella · Aplicações</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;600;700&display=swap">
<style>body{{margin:0;background:{OW};color:{VN};font:16px/1.5 'Hanken Grotesk',sans-serif;padding:48px}}h1{{font-weight:600}}main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:24px}}figure{{margin:0;background:{CR};border-radius:16px;padding:24px}}img{{width:100%;height:auto;display:block}}figcaption{{margin-top:12px;color:#6B4A50;font-size:14px}}</style>
<h1>Aplicações<span style="color:{TOM}">.</span></h1><main>{cards}</main></html>''')
print(list(out))
