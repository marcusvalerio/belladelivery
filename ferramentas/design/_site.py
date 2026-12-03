"""Aplica o design novo no site do cliente (public/index.html). Troca só visual e marcação; a lógica de pedido fica igual."""
import re, os, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); H = os.path.join(R, 'public')
p = os.path.join(H, 'index.html'); s = open(p).read()
if 'design-bella-2026' in s: raise SystemExit('já aplicado')
def rep(a, b, cnt=1):
    global s
    assert a in s, 'faltou: ' + a[:70]
    s = s.replace(a, b, cnt)
def icon(n):
    t = open(os.path.join(R, 'diretriz/icones/svg', n + '.svg')).read()
    return '<svg viewBox="0 0 64 64" aria-hidden="true">' + re.search(r'<svg[^>]*>(.*)</svg>', t, re.S).group(1).replace('#6E2430', 'currentColor').replace('#FBF7F2', 'var(--cut,#FFFBF0)') + '</svg>'
L = open(os.path.join(R, 'diretriz/logo-final/logo-principal.svg')).read()
logo = re.sub(r'<svg[^>]*>', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -740 2754 770" role="img" aria-label="Bella">', L.split('?>', 1)[-1].strip(), 1).replace('#2C2224', 'currentColor').replace('#6E2430', '#F03C22')
css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '_site.css')).read()
# 1. estilos: troca os dois blocos antigos pelo novo
head, rest = s.split('<style>', 1)
rest = rest.split('</style>', 1)[1]
rest = re.sub(r'<style>.*?</style>', '', rest, count=1, flags=re.S)
s = head + '<style>\n/* design-bella-2026 */\n' + css + '</style>' + rest
s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com/css2\?[^"]*">', '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap">', s)
s = s.replace('<meta name="theme-color" content="#fbf3e4">', '<meta name="theme-color" content="#F7F1E1">')
# 2. constantes de marca no JS
rep('const brl=c=>', 'const LOGO=' + json.dumps(logo) + ',IC=' + json.dumps({n: icon(n) for n in ['moto', 'sacola']}) + ';\nconst ARROW=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>\';\nconst X=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>\';\nconst brand=()=>{const n=(D&&D.store&&D.store.name)||"Bella";return /^bella$/i.test(n.trim())?LOGO:esc(n)+\'<span class="dot">.</span>\'};\nconst brl=c=>')
# 3. cardápio
rep('return`<div class="c-band"></div><div class="c-head"><span class="c-logo">${esc(D.store.name||"Bella")}</span><span class="c-pill">${D.open?"●":"○"} ${openLabel()}</span></div>',
    'return`<div class="c-head"><span class="c-logo">${brand()}</span><span class="c-pill ${D.open?"":"off"}"><i></i>${openLabel()}</span></div>\n  <div class="hello"><p>${D.open?"Aberto agora · peça pelo site":"Cozinha fechada agora"}</p><h1>Massa <em>fresca</em>, feita hoje.</h1></div>')
rep('A cozinha está fechada agora. Dá para olhar o cardápio, e os pedidos voltam assim que abrirmos. 🍝', 'Dá para olhar o cardápio. Os pedidos voltam assim que a cozinha abrir.')
rep('<div class="c-hero" data-open="${h.id}" role="button" tabindex="0"><span class="stk">${brl(h.price)}</span><h1>Massa quentinha, do jeito da nonna.</h1><p>${esc(h.name)}. ${h.addons.length?"Turbine com "+esc(h.addons[0][0].toLowerCase())+"!":""}</p><img src="${h.img}" alt=""></div>',
    '<div class="c-hero" data-open="${h.id}" role="button" tabindex="0" aria-label="${esc(h.name)}"><img src="${h.img}" alt=""><div class="glass"><small>${esc(h.tag||"Destaque")}</small><b>${esc(h.name)}</b><span>${brl(h.price)}</span></div><span class="plusb" aria-hidden="true">+</span></div>')
rep('<p class="loyal">🎁 A cada', '<p class="loyal">A cada')
rep('<h2 class="c-sec" id="sec-${esc(c)}">${esc(c)}</h2>', '<h2 class="c-sec" id="sec-${esc(c)}">${esc(c)}<span class="dot">.</span></h2>')
rep('<span class="pr">${p.out?"Esgotado":brl(p.price)}</span><img src="${p.img}" alt="" loading="lazy"><b>${esc(p.name)}</b>${p.tag?`<span class="tg">${esc(p.tag)}</span>`:""}<span class="plus">${p.out?"Volta já":p.steps&&p.steps.length?"Montar →":"Adicionar +"}</span>',
    '<img src="${p.img}" alt="" loading="lazy"><b>${esc(p.name)}</b>${p.tag?`<span class="tg">${esc(p.tag)}</span>`:""}<span class="pr">${p.out?"Acabou hoje":brl(p.price)}</span><span class="plus" aria-hidden="true">+</span>')
rep('<p class="foot">${esc(D.store.name||"Bella")} · ${esc(D.store.addr||"")}</p>', '<div class="foot"><b>${esc(D.store.name||"Bella")}<span class="dot">.</span></b><span>${esc(D.store.addr||"")}</span><span>Massa fresca, feita hoje.</span></div>')
# 4. telas internas
rep('const topbar=(t,s,back)=>`<div class="top"><button class="circle" data-go="${back}" aria-label="Voltar">‹</button><div><h2>${t}</h2><p>${s}</p></div></div>`;',
    'const topbar=(t,s,back)=>`<div class="top"><button class="circle" data-go="${back}" aria-label="Voltar">${ARROW}</button><div><h2>${t}<span class="dot">.</span></h2></div></div>`;')
rep('<div class="empty"><h3>Sacola vazia</h3><p>Volte ao cardápio e escolha algo gostoso.</p></div>', '<div class="empty"><h3>Sacola vazia</h3><p>Volte ao cardápio e escolha seu prato.</p></div>')
rep('topbar("Sua sacola"', 'topbar("Sacola"', 2)
rep('<div class="lbl">Que tal acompanhar?<small>1 toque</small></div>', '<div class="lbl">Quer acompanhar?<small>opcional</small></div>')
rep('<b>+</b></button>`).join("")}</div>`:""}', '<b style="color:var(--tt)">+ Adicionar</b></button>`).join("")}</div>`:""}')
rep('<button data-type="delivery" class="${f.type==="delivery"?"on":""}">🛵 Entregar</button><button data-type="retirada" class="${f.type==="retirada"?"on":""}">🛍️ Retirar no balcão</button>',
    '<button data-type="delivery" class="${f.type==="delivery"?"on":""}">${IC.moto}Entregar</button><button data-type="retirada" class="${f.type==="retirada"?"on":""}">${IC.sacola}Retirar no balcão</button>')
rep('✓ Entregamos aí!', 'Entregamos aí.')
rep('😕 Poxa, ainda não entregamos em', 'Ainda não entregamos em')
rep('<label><small>Observação para a loja (opcional)</small>', '<label><small>Observação para a cozinha ou entregador (opcional)</small>')
rep('${S.cp?S.cp.err?`<p class="zno">${esc(S.cp.err)}</p>`:`<p class="zok">🎟️ ${esc(S.cp.code)}', '${S.cp?S.cp.err?`<p class="zno">${esc(S.cp.err)}</p>`:`<p class="zok">${esc(S.cp.code)}')
rep('<p style="font-size:12.5px;opacity:.6;margin-top:10px">', '<p style="font-size:13px;color:var(--mute);margin-top:10px">')
# barra da sacola no cardápio
rep('<button class="barbtn" data-go="cart"><span>🛍 ${count()} ${count()>1?"itens":"item"}</span><span>Ver sacola · ${brl(sub())}</span></button>',
    '<button class="barbtn" data-go="cart" id="bagbar"><span style="display:flex;align-items:center;gap:10px"><span class="bag-ic" style="--cut:var(--fg);color:var(--bg)">${IC.sacola}</span><span>${count()} ${count()>1?"itens":"item"}<small>${brl(sub())}</small></span></span><span>Ver sacola</span></button>')
# 5. folha do prato
rep('<button class="circle" data-close aria-label="Fechar">✕</button>', '<button class="circle" data-close aria-label="Fechar">${X}</button>')
rep('<div class="lbl">Turbine seu prato<small>opcional</small></div>', '<div class="lbl">Extras<small>opcional</small></div>')
rep('${D.open?"Adicionar · "+brl(tot):"Loja fechada agora"}', '${D.open?"Adicionar à sacola · "+brl(tot):"Cozinha fechada agora"}')
# 6. confirmação
rep('''return`<div class="done"><p style="font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--p-accent)">Pedido #${t.num}</p>
   <h2>${t.status==="cancelado"?"Pedido não aceito":t.status==="entregue"?"Chegou! Bom apetite.":"Pedido feito!"}</h2>
   <p style="opacity:.65;margin-top:8px;font-size:14px">''',
    '''return`<div class="done"><div class="grazie ${t.status==="cancelado"?"no":""}"><p class="k">Pedido #${t.num}</p>
   <h2>${t.status==="cancelado"?"Pedido não aceito.":t.status==="entregue"?"Buon appetito!":"Grazie!"}</h2>${t.status!=="cancelado"&&t.status!=="entregue"?`<p class="s">Pedido confirmado.</p>`:""}</div>
   <p>''')
rep('"Bom apetite!"', '"Buon appetito!"', 2)
rep('<button class="barbtn" style="margin-top:18px;justify-content:center" data-act="again">Fazer outro pedido</button>', '<button class="barbtn" style="margin-top:18px;justify-content:center;box-shadow:none" data-act="again">Pedir de novo</button>')
# 7. movimento: prato voa até a sacola e a sacola estufa
rep('S.sheet=null;render(true);toast("Adicionado à sacola ✓");return}',
    'const im=phone.querySelector(".sheetimg img"),r0=im&&im.getBoundingClientRect();S.sheet=null;render(true);fly(im,r0);return}')
rep('S.cart.push({key:d.quick+"||",pid:+d.quick,sel:{},adds:[],note:"",qty:1});render(true);toast("Adicionado ✓");return}',
    'S.cart.push({key:d.quick+"||",pid:+d.quick,sel:{},adds:[],note:"",qty:1});render(true);toast("Foi pra sacola ✓");return}')
rep('phone.addEventListener("click",async e=>{', '''const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
function fly(im,r0){const bag=document.getElementById("bagbar");
  const done=()=>{toast("Foi pra sacola ✓");if(bag){bag.classList.remove("puff");void bag.offsetWidth;bag.classList.add("puff")}};
  if(RM||!im||!r0||!bag||!im.animate){done();return}
  const c=im.cloneNode();c.className="flyer";const sz=Math.min(r0.width,180),x0=r0.left+r0.width/2-sz/2,y0=r0.top+r0.height/2-sz/2;
  Object.assign(c.style,{left:x0+"px",top:y0+"px",width:sz+"px",height:sz+"px"});document.body.appendChild(c);
  const b=bag.getBoundingClientRect(),dx=b.left+36-(x0+sz/2),dy=b.top+b.height/2-(y0+sz/2);
  c.animate([{transform:"translate(0,0) scale(1)",opacity:1},{transform:`translate(${dx*.5}px,${dy*.5-90}px) scale(.55)`,opacity:1,offset:.55},{transform:`translate(${dx}px,${dy}px) scale(.12)`,opacity:.5}],{duration:620,easing:"cubic-bezier(.5,0,.6,1)"}).onfinish=()=>{c.remove();done()}}
phone.addEventListener("click",async e=>{''')
open(p, 'w').write(s); print('ok', len(s))
