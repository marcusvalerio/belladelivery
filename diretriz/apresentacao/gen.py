import json,re,os,datetime
D='/home/user/belladelivery/diretriz'
A={'home':'e5111ba71ed0c017a346e31a4e0ba0e0','offer':'3b339cde62e55254660a0066b0297d8d','build':'00e56893d5d92dd2adfea7e6b75b69e4','bag':'ddd42231442cb32f976eaf2459c8916a','grazie':'afa354ffdda3590760957b1310c6f9d5','track':'d7c3e2ba436bdb7bb043b27cb2cdba8c','desk':'294c2de45904b17c19b45dd65c7cb24a','salmao':'7519b60ec907e5a2c939c7638a5d6794','lado':'4a39f3b6387d8709b6c0558d2663e267','emb':'8c62b77663e895a2f92d79db08902262'}
B=lambda k:'/_blob/'+A[k]
VN,TOM,TT,ICE,OW,CR,MU='#3F121D','#F03C22','#B8301B','#BEE3EA','#F7F1E1','#FFFBF0','#6B4A50'
def logo(w,ink,dot,label='Bella'):
  s=open(f'{D}/logo-final/logo-principal.svg').read()
  inner=re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1).replace('#2C2224',ink).replace('#6E2430',dot)
  sc=w/2929;h=round(770*sc)
  return f'<svg aria-label="{label}" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g transform="scale({sc:.5f}) translate(10,740)">{inner}</g></svg>'
def icon(n,sz,ink,bg,label=None):
  s=open(f'{D}/icones/svg/{n}.svg').read()
  inner=re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1).replace('#6E2430',ink).replace('#FBF7F2',bg)
  return f'<svg aria-label="{label or n}" width="{sz}" height="{sz}" viewBox="0 0 {sz} {sz}"><g transform="scale({sz/64:.4f})">{inner}</g></svg>'
S={}
def sl(id,cls,body,notes='',tr='fade'):
  S[id]=f'<section id="{id}" class="{cls}" data-transition="{tr}">\n{body}\n<aside>{notes}</aside>\n</section>\n'
# 1 cover
sl('cover','dark',f'''<div class="cov">{logo(1100,TOM,OW)}</div>
<p class="kicker ice" style="position:absolute;left:128px;top:128px;width:900px">Branding book · 2026</p>
<p class="lead on" style="position:absolute;left:128px;bottom:128px;width:1100px">Massa fresca, feita hoje. A identidade e o app do delivery Bella.</p>''','Abertura. A logo em tomate sobre vinho noite, com o ponto off-white.')
# 2 essência
sl('essencia','light','''<p class="kicker">01 · Essência</p>
<h1 class="big">Massa <span class="t">fresca</span>,<br>feita hoje<span class="t">.</span></h1>
<div class="row3" style="margin-top:72px">
<div><h3>O que somos</h3><p>Uma cozinha de massas que entrega em casa o que serve no balcão.</p></div>
<div><h3>Como falamos</h3><p>Curto, quente e direto. Italiano na medida, sem caricatura.</p></div>
<div><h3>O que o app promete</h3><p>Pedir é fácil de achar e rápido de fazer, em poucos toques.</p></div></div>''','A frase central da marca e os três princípios.')
# 3 logo
sl('logo','light',f'''<p class="kicker">02 · Logo</p><h2>Bella<span class="t">.</span> em Zodiak 700, vetorizada.</h2>
<div class="logobox">{logo(1200,VN,TOM)}</div>
<div class="row3"><div><h3>Os dois “l” unidos</h3><p>Fundidos na base. É o traço de identidade da palavra.</p></div><div><h3>O ponto</h3><p>Fecha o nome como uma frase dita com certeza.</p></div><div><h3>Vetor, não fonte</h3><p>O espaçamento não muda em tamanhos pequenos.</p></div></div>''','Construção da logo.')
# 4 uso logo
sl('logo-uso','light',f'''<p class="kicker">02 · Logo</p><h2>Quatro fundos, sempre com contraste.</h2>
<div class="grid4">
<div class="tile" style="background:{VN}">{logo(330,TOM,OW)}</div>
<div class="tile" style="background:{TOM}">{logo(330,VN,OW)}</div>
<div class="tile" style="background:{OW};border:2px solid #E3D8C2">{logo(330,VN,TOM)}</div>
<div class="tile" style="background:{ICE}">{logo(330,VN,TOM)}</div></div>
<div class="row3" style="margin-top:56px"><div><p><b>Área livre</b> igual à altura do “a” em volta da logo.</p></div><div><p><b>Mínimo</b> de 80px de largura na tela, 20mm no impresso.</p></div><div><p><b>Nunca</b> esticar, girar, contornar ou trocar o ponto de cor fora destes pares.</p></div></div>''','Pares de cor aprovados.')
# 5 ponto
sl('ponto','dark',f'''<p class="kicker ice">03 · Assinatura</p>
<h1 class="big on">Sacola<span class="t">.</span><br>Saiu para entrega<span class="t">.</span><br>Escolhidos pela cozinha<span class="t">.</span></h1>
<p class="lead on" style="margin-top:56px;width:1300px">O ponto tomate fecha todo título de tela e de seção. Liga cada página à logo sem precisar mostrá-la.</p>''','O ponto como assinatura.')
# 6 cores
sw=[('Vinho noite',VN,'Texto, cabeçalhos, telas de status',OW),('Tomate',TOM,'Ação: pedir, adicionar, continuar',VN),('Tomate texto',TT,'Preço e link no claro · 5,4:1',OW),('Gelo',ICE,'Só recado, em pontos',VN),('Off-white',OW,'Fundo do app',VN),('Creme',CR,'Cartões',VN)]
sl('cores','light','<p class="kicker">04 · Cores</p><h2>Seis cores, cada uma com um trabalho.</h2><div class="sw">'+''.join(f'<div class="swc"><div class="chip" style="background:{h};{"border:2px solid #E3D8C2;" if h in (OW,CR) else ""}"><p style="color:{t};font-size:28px;font-weight:600">{h}</p></div><h3>{n}</h3><p class="small">{d}</p></div>' for n,h,d,t in sw)+'</div>','Paleta.')
# 7 proporção
sl('proporcao','light',f'''<p class="kicker">04 · Cores</p><h2>A proporção que faz parecer Bella.</h2>
<div class="bar"><div style="flex:55;background:{OW};border:2px solid #E3D8C2"><p>Off-white 55%</p></div><div style="flex:15;background:{CR};border:2px solid #E3D8C2"><p>Creme 15%</p></div><div style="flex:15;background:{VN}"><p style="color:{OW}">Vinho 15%</p></div><div style="flex:10;background:{TOM}"><p>Tomate 10%</p></div><div style="flex:5;background:{ICE}"><p>5%</p></div></div>
<div class="row3" style="margin-top:64px"><div><h3>Base calma</h3><p>Off-white e creme deixam a comida ser a cor da tela.</p></div><div><h3>Tomate só em ação</h3><p>Se é tomate, dá para tocar. Navegação fica neutra.</p></div><div><h3>Tomate como momento</h3><p>Tela cheia só em confirmação, splash e story.</p></div></div>''','70/15/10/5.')
# 8 gelo
sl('gelo','dark',f'''<p class="kicker ice">04 · Cores</p><h2 class="on">Gelo é a cor do recado.</h2>
<div class="g2"><div class="gbox" style="background:{VN};border:2px solid #5A2733"><p class="ice" style="font-size:28px;font-weight:600">PEDIDO #1042</p><p class="on" style="font-size:64px;font-weight:600;font-family:'Hanken Grotesk'">Massa <span style="color:{ICE}">fresca</span>, feita hoje.</p><p class="small on">Sobre vinho: liberado em qualquer tamanho · 11,7:1</p></div>
<div class="gbox" style="background:{TOM}"><p style="font-size:120px;font-weight:600;font-family:'Hanken Grotesk';color:{ICE};line-height:1">Grazie!</p><p class="small" style="color:{VN}">Sobre tomate: só palavra grande, 28px ou mais. Nunca preço, botão ou texto corrido.</p></div></div>''','Regras do gelo.')
# 9 tipografia
sl('tipo','light',f'''<p class="kicker">05 · Tipografia</p><h2>Hanken Grotesk nos títulos, Inter no texto.</h2>
<div class="g2"><div><p class="spec" style="font-family:'Hanken Grotesk';font-size:160px;font-weight:600;line-height:1">Aa</p><p class="small">Hanken Grotesk · 600 · −0,02em</p><p style="font-family:'Hanken Grotesk';font-size:44px;font-weight:600;margin-top:24px">Espaguete ao sugo</p></div>
<div><p class="spec" style="font-size:160px;line-height:1">Aa</p><p class="small">Inter · 400 / 500 / 600</p><p style="margin-top:24px">Molho de tomate italiano cozido por 4 horas, manjericão e parmesão ralado na hora.</p></div></div>
<p class="small" style="margin-top:48px">Escala 1,2 sobre 16px: 13 · 16 · 19 · 23 · 28 · 33 · 40. Hierarquia por peso e cor antes de tamanho.</p>''','Peso dos títulos subiu de 400 para 600 nesta versão.')
# 10 medidas
sl('medidas','light',f'''<p class="kicker">06 · Medidas</p><h2>Espaço de 8 em 8, curvas suaves, toque generoso.</h2>
<div class="row3" style="margin-top:56px">
<div><div class="mrow"><div class="sq" style="width:32px;height:32px"></div><div class="sq" style="width:48px;height:48px"></div><div class="sq" style="width:64px;height:64px"></div><div class="sq" style="width:96px;height:96px"></div></div><h3>Espaço</h3><p>4 · 8 · 12 · 16 · 24 · 32 · 48 · 64</p></div>
<div><div class="mrow"><div class="rd" style="border-radius:7px"></div><div class="rd" style="border-radius:12px"></div><div class="rd" style="border-radius:16px"></div><div class="rd" style="border-radius:60px"></div></div><h3>Curvas</h3><p>7 botão · 12 cartão · 16 painel · pílula em chips</p></div>
<div><div class="mrow"><div class="tch"><p>44px</p></div></div><h3>Toque</h3><p>Nada clicável menor que 44px. Grade de 4, 8 e 12 colunas, até 1240px.</p></div></div>''','Medidas.')
# 11 ícones
names=['espaguete','penne','farfalle','fusilli','rigatoni','ravioli','tomate','manjericao','alho','queijo','pimenta','garfo','bebida','sacola','moto','quentinho']
sl('icones','light','<p class="kicker">07 · Ícones</p><h2>Silhueta cheia, detalhe recortado. Carimbo de trattoria.</h2><div class="icg">'+''.join(f'<div class="icc">{icon(n,120,TOM,CR)}</div>' for n in names)+'</div><p class="small" style="margin-top:32px">Grade 64 · recorte de 3px na cor do fundo · legível em 32px · uso em tomate sobre claro, ou off-white sobre tomate e vinho.</p>','16 ícones. Espaguete em fios entrelaçados.')
# 12 vidro
sl('vidro','light',f'''<p class="kicker">08 · Vidro</p><h2>Vidro só sobre foto, nunca em cartão comum.</h2>
<div class="vg">
<div class="vc"><img src="{B('salmao')}" alt="Prato em destaque" style="width:100%;height:100%;object-fit:cover"><div class="gl lt"><p style="font-family:'Hanken Grotesk';font-weight:600;font-size:32px">Espaguete ao sugo</p><p style="font-weight:600">R$ 42,00</p></div></div>
<div class="vc"><img src="{B('lado')}" alt="Montador" style="width:100%;height:100%;object-fit:cover"><div class="gl dk"><p class="ice small" style="font-weight:600">Seu prato</p><p style="font-family:'Hanken Grotesk';font-size:32px;color:{OW}">Penne · Pesto</p></div></div>
<div class="vc"><img src="{B('emb')}" alt="Embalagem" style="width:100%;height:100%;object-fit:cover"><div class="gl dk"><p style="font-family:'Hanken Grotesk';font-weight:600;font-size:56px;color:{OW}">12 min</p></div></div></div>
<div class="row3" style="margin-top:32px"><p class="small"><b>Claro e transparente</b>: destaque. Pequeno, só nome e preço.</p><p class="small"><b>Vinho</b>: montador e entrega, onde há informação viva.</p><p class="small"><b>Off-white</b>: barra das telas internas, para nada ficar solto.</p></div>''','Três vidros.')
# 13 movimento sacola (embed)
emb1='''<!doctype html><style>
*{margin:0;box-sizing:border-box}body{background:#F7F1E1;font-family:-apple-system,system-ui,sans-serif;height:100vh;overflow:hidden}
.ph{position:absolute;left:50%;top:40px;width:420px;height:620px;margin-left:-210px;background:#F7F1E1;border:3px solid #E3D8C2;border-radius:48px;overflow:hidden}
.top{height:96px;display:flex;align-items:center;justify-content:space-between;padding:0 28px;border-bottom:2px solid #E3D8C2}
.lg{font:700 40px Georgia,serif;color:#3F121D}.lg i{color:#F03C22;font-style:normal}
.bag{background:#3F121D;color:#F7F1E1;font-size:24px;font-weight:600;padding:12px 18px;border-radius:10px;display:flex;gap:10px;align-items:center;animation:puff 3.6s infinite}
.n{background:#F03C22;color:#3F121D;border-radius:99px;width:32px;height:32px;display:grid;place-items:center;font-size:20px;position:relative;overflow:hidden}
.n span{position:absolute;animation:num 3.6s infinite}.n span+span{animation-name:num2}
.card{position:absolute;left:28px;top:130px;width:260px;height:260px;border-radius:20px;background:#FFFBF0;border:2px solid #E3D8C2;display:grid;place-items:center}
.plus{position:absolute;left:220px;top:330px;width:56px;height:56px;border-radius:10px;background:#F03C22;color:#3F121D;font-size:36px;display:grid;place-items:center;animation:tap 3.6s infinite}
.fly{position:absolute;left:58px;top:160px;width:200px;height:200px;border-radius:20px;background:#FFFBF0;display:grid;place-items:center;box-shadow:0 20px 40px -14px rgba(63,18,29,.5);opacity:0;animation:fly 3.6s infinite cubic-bezier(.5,0,.6,1)}
.t{position:absolute;left:28px;top:410px;font-size:28px;color:#3F121D;font-weight:600}.p{position:absolute;left:28px;top:450px;font-size:26px;color:#B8301B;font-weight:600}
svg{width:150px;height:150px}
@keyframes tap{0%,18%{transform:scale(1)}22%{transform:scale(.88)}27%,100%{transform:scale(1)}}
@keyframes fly{0%,24%{opacity:0;transform:translate(0,0) scale(1)}26%{opacity:1;transform:translate(0,0) scale(1)}40%{opacity:1;transform:translate(120px,-140px) scale(.55)}52%{opacity:.4;transform:translate(205px,-195px) scale(.1)}53%,100%{opacity:0;transform:translate(205px,-195px) scale(.1)}}
@keyframes puff{0%,52%{transform:scale(1)}58%{transform:scale(1.18,1.25)}65%{transform:scale(.94)}71%{transform:scale(1.05)}77%,100%{transform:scale(1)}}
@keyframes num{0%,54%{transform:translateY(0)}60%,100%{transform:translateY(-40px)}}
@keyframes num2{0%,54%{transform:translateY(40px)}60%,100%{transform:translateY(0)}}
</style><div class="ph"><div class="top"><div class="lg">Bella<i>.</i></div><div class="bag">Sacola <div class="n"><span>0</span><span>1</span></div></div></div>
<div class="card">ICON</div><div class="plus">+</div><div class="t">Fusilli ao pesto</div><div class="p">R$ 46,00</div><div class="fly">ICON</div></div>'''
ic=icon('fusilli',150,TOM,CR)
emb1=emb1.replace('ICON',ic)
assert len(emb1.encode())<16000,len(emb1)
sl('mov-sacola','light',f'''<p class="kicker">09 · Movimento</p><h2 style="width:760px">O prato voa até a sacola, e a sacola estufa.</h2>
<div style="width:760px;margin-top:40px"><p>É a assinatura de movimento da marca. Responde à dúvida “foi mesmo?” sem texto.</p>
<ul class="lst"><li>Toque no + encolhe para 0,94</li><li>O prato faz um arco até a sacola em 620ms</li><li>A sacola estufa e volta, como se enchesse</li><li>O número sobe junto</li><li>Com “reduzir movimento”: sem voo, só o número</li></ul></div>
<x-embed style="position:absolute;left:1000px;top:200px;width:792px;height:720px">{emb1}</x-embed>''','Demo ao vivo no modo Apresentar.')
# 14 micro (embed)
emb2=f'''<!doctype html><style>
*{{margin:0;box-sizing:border-box}}body{{background:#F7F1E1;font-family:-apple-system,system-ui,sans-serif;height:100vh;overflow:hidden;display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px;padding:20px}}
.c{{background:#FFFBF0;border:2px solid #E3D8C2;border-radius:24px;padding:24px;position:relative;overflow:hidden}}
.lb{{font-size:24px;color:#6B4A50;font-weight:600;margin-bottom:20px}}
.gl{{background:#3F121D;border-radius:18px;padding:20px;height:220px;display:flex;flex-direction:column;gap:14px}}
.gl p{{color:#BEE3EA;font-size:22px;font-weight:600}}.pl{{display:flex;gap:12px}}.pl span{{width:64px;height:64px;opacity:0;animation:pop 4s infinite both}}
.pl span:nth-child(2){{animation-delay:.6s}}.pl span:nth-child(3){{animation-delay:1.2s}}
@keyframes pop{{0%{{opacity:0;transform:scale(.5)}}8%{{opacity:1;transform:scale(1.08)}}12%,85%{{opacity:1;transform:scale(1)}}95%,100%{{opacity:0}}}}
.op{{display:flex;flex-direction:column;gap:12px}}.op div{{height:64px;border-radius:12px;border:2px solid #E3D8C2;background:#fff;font-size:26px;display:flex;align-items:center;padding:0 18px;color:#3F121D;animation:sl 3s infinite both}}
.op div:nth-child(2){{animation-delay:.06s}}.op div:nth-child(3){{animation-delay:.12s}}
@keyframes sl{{0%{{opacity:0;transform:translateX(24px)}}10%,90%{{opacity:1;transform:none}}100%{{opacity:1}}}}
.dk{{background:#3F121D;border-radius:18px;height:300px;padding:24px;color:#F7F1E1;display:flex;flex-direction:column;justify-content:center;gap:10px}}
.eta{{font-size:88px;font-weight:700;height:100px;overflow:hidden;position:relative}}.eta span{{position:absolute;animation:r 6s infinite}}.eta span:nth-child(2){{animation-delay:-3s}}
@keyframes r{{0%{{transform:translateY(100%);opacity:0}}8%,45%{{transform:none;opacity:1}}50%,100%{{transform:translateY(-100%);opacity:0}}}}
.br{{height:10px;border-radius:9px;background:rgba(247,241,225,.2);overflow:hidden}}.br i{{display:block;height:100%;background:#F03C22;width:100%;transform-origin:left;animation:b 6s infinite}}
@keyframes b{{0%{{transform:scaleX(.3)}}50%,100%{{transform:scaleX(.75)}}}}
</style>
<div class="c"><p class="lb">Pop no prato</p><div class="gl"><p>Seu prato</p><div class="pl"><span>{icon('penne',64,TOM,VN)}</span><span>{icon('manjericao',64,TOM,VN)}</span><span>{icon('queijo',64,TOM,VN)}</span></div></div></div>
<div class="c"><p class="lb">Deslize entre passos</p><div class="op"><div>Sugo de tomate</div><div>Pesto</div><div>Quatro queijos</div></div></div>
<div class="c"><p class="lb">Contador da entrega</p><div class="dk"><div class="eta"><span>30 min</span><span>12 min</span></div><div class="br"><i></i></div></div></div>'''
assert len(emb2.encode())<16000,len(emb2)
sl('mov-micro','light',f'''<p class="kicker">09 · Movimento</p><h2>Microinterações: curtas, só quando informam.</h2>
<x-embed style="position:absolute;left:128px;top:330px;width:1664px;height:470px">{emb2}</x-embed>
<p class="small" style="position:absolute;left:128px;top:830px;width:1664px">Só posição, escala e opacidade · 200 a 620ms · curva cubic-bezier(.2,.8,.2,1) · tudo desliga com “reduzir movimento”.</p>''','Demo ao vivo.')
# 15 padrões
def phone(k,alt):return f'<div class="phn"><img src="{B(k)}" alt="{alt}" style="width:340px;height:736px;object-fit:cover;border-radius:36px"></div>'
sl('padroes','light',f'''<p class="kicker">10 · Padrões de tela</p><h2>Três padrões que tiram a dúvida do cliente.</h2>
<div class="pp">{phone('offer','Oferta de bebida')}<div class="ptx"><h3>Foi pra sacola</h3><p class="small">Foto, nome e preço do que entrou. A bebida vem em lista, uma vez só, com “Agora não” do mesmo tamanho.</p></div>
{phone('build','Montador')}<div class="ptx"><h3>Monte seu prato</h3><p class="small">Avança sozinho. As escolhas viram chips para trocar. Proteína e extras são opcionais.</p></div></div>''','')
# 16 telas
sl('telas','dark',f'''<p class="kicker ice">11 · O app</p><h2 class="on">Do cardápio ao Grazie!</h2>
<div class="pr5">{''.join(f'<img src="{B(k)}" alt="{a}" style="width:300px;height:650px;object-fit:cover;border-radius:32px">' for k,a in [('home','Home'),('bag','Sacola'),('grazie','Confirmação'),('track','Acompanhamento')])}</div>''','Fluxo principal.')
# 17 desktop
sl('desktop','light',f'''<p class="kicker">11 · O app</p><h2>No computador, a mesma marca com mais espaço.</h2>
<img src="{B('desk')}" alt="Home no computador" style="width:1300px;height:731px;object-fit:cover;object-fit:cover;border-radius:20px;margin-top:24px;border:2px solid #E3D8C2">''','')
# 18 voz
sl('voz','light',f'''<p class="kicker">12 · Voz</p><h2>Como a Bella escreve.</h2>
<table class="tb"><tr><th style="width:34%">Momento</th><th style="width:33%">Escrevemos</th><th style="width:33%">Evitamos</th></tr>
<tr><td>Abertura</td><td>Massa fresca, feita hoje.</td><td>A melhor massa da cidade!!!</td></tr>
<tr><td>Oferta</td><td>Quer uma bebida para acompanhar?</td><td>Não esqueça sua bebida!</td></tr>
<tr><td>Recusa</td><td>Agora não</td><td>Não, obrigado, não quero</td></tr>
<tr><td>Confirmação</td><td>Grazie! Pedido confirmado.</td><td>Mamma mia, deu certo!</td></tr>
<tr><td>Entrega</td><td>Saiu para entrega.</td><td>Seu pedido está voando!</td></tr></table>''','Italiano na medida.')
# 19 fotos
sl('fotos','light',f'''<p class="kicker">13 · Próximo passo</p><h2>Fotos de sexta: o que precisamos.</h2>
<div class="row3" style="margin-top:56px"><div><h3>Cartões · quadrado</h3><p>Prato de cima ou a 45°, fundo claro e liso, luz de janela.</p></div><div><h3>Destaque · vertical 4:5</h3><p>Prato inteiro com espaço embaixo para o vidro.</p></div><div><h3>Montador e entrega · horizontal</h3><p>Massa crua, molho no fogo, embalagem fechada.</p></div></div>
<p class="small" style="margin-top:64px">As fotos atuais do app são provisórias, de outro cardápio, só para ver a composição.</p>''','')
# 20 fecho
sl('grazie','tom',f'''<p style="font-family:'Hanken Grotesk';font-weight:600;font-size:280px;line-height:1;color:{ICE}">Grazie!</p>
<div style="position:absolute;right:128px;bottom:128px">{logo(500,VN,OW)}</div>''','Fecho.','fade')
order=list(S)
os.makedirs('project/slides',exist_ok=True)
for k,v in S.items(): open(f'project/slides/{k}.html','w').write(v)
deck={"v":5,"createdOnFiles":{"v":1,"at":datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":"Bella · Branding book","order":order,"cover":"cover",
"sections":{"s1":{"description":"Essência e logo","start":"cover"},"s2":{"description":"Cores, tipo e medidas","start":"cores"},"s3":{"description":"Ícones, vidro e movimento","start":"icones"},"s4":{"description":"App, voz e próximos passos","start":"padroes"}},
"faces":{"hanken-grotesk":{"family":"Hanken Grotesk","href":"https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;600;700&display=swap"},"inter":{"family":"Inter","href":"https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap"}},"designSystems":[]}
json.dump(deck,open('project/deck.json','w'),ensure_ascii=False,indent=1)
css=f'''section{{padding:128px;font-family:'Inter',sans-serif;color:{VN};font-size:32px;line-height:1.4;box-sizing:border-box}}
.light{{background:{OW}}}.dark{{background:{VN};color:{OW}}}.tom{{background:{TOM};color:{VN}}}
h1,h2,h3{{font-family:'Hanken Grotesk',sans-serif;font-weight:600;letter-spacing:-0.02em;line-height:1.1}}
h2{{font-size:64px;margin-bottom:24px}}h3{{font-size:36px;margin-bottom:8px}}
.big{{font-size:120px;line-height:1.02}}.t{{color:{TOM}}}.on{{color:{OW}}}.ice{{color:{ICE}}}
.kicker{{font-size:28px;font-weight:600;color:{TT};margin-bottom:24px}}.dark .kicker{{color:{ICE}}}
.lead{{font-size:40px;line-height:1.3}}.small{{font-size:26px;color:{MU}}}.dark .small{{color:#D9C9C4}}
.cov{{position:absolute;left:128px;top:380px;width:1100px}}
.row3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:56px}}
.logobox{{background:{CR};border:2px solid #E3D8C2;border-radius:24px;height:440px;display:flex;align-items:center;justify-content:center;margin:24px 0 48px}}
.grid4{{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:24px;margin-top:24px}}.tile{{height:300px;border-radius:20px;display:flex;align-items:center;justify-content:center;box-sizing:border-box}}
.sw{{display:grid;grid-template-columns:repeat(6,1fr);gap:24px;margin-top:32px}}.chip{{height:340px;border-radius:20px;display:flex;align-items:flex-end;padding:20px;margin-bottom:20px;box-sizing:border-box}}
.bar{{display:flex;height:220px;border-radius:20px;overflow:hidden;margin-top:40px}}.bar div{{display:flex;align-items:flex-end;padding:20px;box-sizing:border-box}}.bar p{{font-size:26px;font-weight:600}}
.g2{{display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:40px}}.gbox{{border-radius:24px;padding:48px;height:520px;display:flex;flex-direction:column;justify-content:space-between;box-sizing:border-box}}
.mrow{{display:flex;gap:16px;align-items:flex-end;height:120px;margin-bottom:24px}}.sq{{background:{TOM}}}.rd{{width:96px;height:96px;background:{CR};border:3px solid {VN};box-sizing:border-box}}
.tch{{width:120px;height:120px;border-radius:12px;border:3px dashed {TOM};display:flex;align-items:center;justify-content:center}}.tch p{{font-size:28px;font-weight:600}}
.icg{{display:grid;grid-template-columns:repeat(8,1fr);gap:20px;margin-top:24px}}.icc{{background:{CR};border:2px solid #E3D8C2;border-radius:20px;height:180px;display:flex;align-items:center;justify-content:center}}
.vg{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px;margin-top:16px}}.vc{{position:relative;height:500px;border-radius:24px;overflow:hidden}}
.gl{{position:absolute;left:20px;bottom:20px;padding:20px 24px;border-radius:18px;width:380px;box-sizing:border-box}}.gl p{{font-size:26px}}
.gl.lt{{background:rgba(255,251,240,.6);border:1px solid rgba(255,255,255,.6)}}.gl.dk{{background:rgba(63,18,29,.72);border:1px solid rgba(247,241,225,.2)}}
.lst{{margin-top:28px;font-size:30px;line-height:1.6}}
.pp{{display:flex;gap:40px;align-items:center;margin-top:8px}}.ptx{{width:420px}}
.pr5{{display:flex;gap:40px;margin-top:24px}}
.tb{{margin-top:32px;font-size:30px;color:{VN};width:100%}}
'''
open('project/deck.css','w').write(css)
print(order,[ (k,len(v)) for k,v in S.items() if len(v)>40000])
