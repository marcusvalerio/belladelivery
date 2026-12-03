"""Tela simples do motoboy (/motoboy, /central/motoboy, /<loja>/motoboy), tela da cozinha maior e nota do pedido para imprimir."""
import re, os, json
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
p = os.path.join(R, 'public/admin.html'); s = open(p).read()
if 'vMoto' in s: raise SystemExit('já aplicado')
def rep(a, b):
    global s
    assert a in s, 'faltou: ' + a[:80]
    s = s.replace(a, b, 1)
L = open(os.path.join(R, 'diretriz/logo-final/logo-principal.svg')).read()
logo = re.sub(r'<svg[^>]*>', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -740 2754 770" role="img" aria-label="Bella">', L.split('?>', 1)[-1].strip(), count=1).replace('#2C2224', 'currentColor').replace('#6E2430', 'currentColor')

# ---------- rota: /motoboy ----------
rep('(function(){var s=location.pathname.split("/").filter(Boolean)[0]||"";',
    '(function(){var P=location.pathname.split("/").filter(Boolean),s=P[0]||"";window.MOTO=P[P.length-1]==="motoboy";if(window.MOTO&&(P.length===1||s==="central"))s="bella";')

# ---------- login só com entregadores ----------
rep('<div class="users">${S.loginUsers.map(u=>', '<div class="users">${S.loginUsers.filter(u=>!window.MOTO||u.role==="entregador").map(u=>')
rep('<p class="sub" style="margin:10px auto 18px">Quem está entrando?</p>', '<p class="sub" style="margin:10px auto 18px">${window.MOTO?"Entregador, toque no seu nome":"Quem está entrando?"}</p>')

# ---------- render: modo motoboy ----------
rep('  const role=u.role,nav=NAV.filter', '''  if(window.MOTO){document.body.classList.add("moto");
    if(u.role!=="entregador"){app.innerHTML=`<div class="login"><span class="logo" style="font-size:40px">${esc(window.LOJA_NOME||"Bella")}<span class="dot">.</span></span><p class="sub" style="margin:12px auto 20px">Esta página é só para entregadores.</p><a class="btn" href="${PAINEL}">Ir para o painel</a> <button class="btn ghost" data-act="logout">Sair</button></div>`;return}
    S.courier=u.rider;app.innerHTML=vMoto();return}
  const role=u.role,nav=NAV.filter''')

MOTO_JS = r'''
/* ----- Tela do motoboy (/motoboy): uma coisa por vez, botões grandes ----- */
const MLOGO=__LOGO__;
function vMoto(){const r=S.riders.find(x=>x.id===S.courier);if(!r)return`<p class="empty">Entregador não encontrado. Fale com a loja.</p>`;
  const L=riderOrders(r.id),avail=S.orders.filter(o=>o.status==="pronto"&&o.type==="delivery"),me=cur();
  const doneT=S.orders.filter(o=>o.rider===r.id&&o.status==="entregue"&&o.dAt>=T0()).length;
  let b="";
  if(!r.online)b=`<div class="m-off"><h2>Bom turno, ${esc(r.name.split(" ")[0])}<span class="dot">.</span></h2><p>Quando estiver pronto, toque no botão para começar a receber entregas.</p><button class="m-big m-go" data-act="online">Começar a trabalhar</button></div>`;
  else if(L.length){const o=L[0],tr=o.pay==="dinheiro"&&o.troco>total(o)?o.troco-total(o):0;
    const map=o.lat?`https://www.google.com/maps/dir/?api=1&destination=${o.lat},${o.lng}`:`https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(o.addr+", "+o.bairro)}`;
    b=`<p class="m-step">Entrega ${1} de ${L.length}</p>
    <article class="m-card"><p class="m-num">Pedido #${o.num??"…"}</p><h2>${esc(o.cliente)}</h2><p class="m-addr">${esc(o.addr)}${o.bairro?`<br><span>${esc(o.bairro)}</span>`:""}</p>
     ${o.obs?`<p class="m-obs">${esc(o.obs)}</p>`:""}
     <div class="m-pay ${o.pay}">${o.pay==="dinheiro"?`<small>Receber em dinheiro</small><b>${brl(total(o))}</b>${tr?`<span>Levar ${brl(tr)} de troco</span>`:""}`:o.pay==="cartao"?`<small>Receber na maquininha</small><b>${brl(total(o))}</b>`:`<small>Já está pago</small><b>Só entregar</b>`}</div>
     <div class="m-two"><a class="m-btn" href="${map}" target="_blank" rel="noopener">${MIC.moto}Abrir mapa</a><a class="m-btn" href="tel:${o.fone.replace(/\D/g,"")}">${MIC.fone}Ligar</a></div></article>
    ${!o.arrived?`<button class="m-big m-go" data-act="arrive" data-id="${o.id}">Cheguei no endereço</button>`
     :`<label class="m-lbl" for="code">Peça ao cliente o código de 4 números</label><input class="m-code" id="code" maxlength="4" inputmode="numeric" autocomplete="one-time-code" placeholder="0000"><button class="m-big m-go" data-act="cfinish" data-id="${o.id}">Entreguei</button>`}
    <details class="m-prob"><summary>Tive um problema</summary><div class="m-two"><button class="m-btn" data-act="problem" data-id="${o.id}" data-r="Cliente ausente">Cliente não atende</button><button class="m-btn" data-act="problem" data-id="${o.id}" data-r="Endereço não encontrado">Não achei o endereço</button></div></details>
    ${L.length>1?`<p class="m-step" style="margin-top:22px">Depois</p>${L.slice(1).map(x=>`<div class="m-row"><b>#${x.num??"…"}</b><span>${esc(x.bairro||x.addr)}</span><em>${x.pay==="pix"?"pago":brl(total(x))}</em></div>`).join("")}`:""}`}
  else b=`<p class="m-step">Prontos na loja</p>${avail.map(o=>`<div class="m-pick"><div><b>#${o.num??"…"} · ${esc(o.bairro||"")}</b><span>${km(dist(STORE,o.pt))} da loja · você ganha ${brl(o.fee)}</span></div><button class="m-btn m-go" data-act="caccept" data-id="${o.id}">Pegar</button></div>`).join("")||`<div class="m-off"><h2>Tudo calmo<span class="dot">.</span></h2><p>Quando um pedido ficar pronto, ele aparece aqui e o celular apita.</p></div>`}`;
  return`<div class="m-wrap"><header class="m-top"><span class="m-logo">${/^bella$/i.test((window.LOJA_NOME||"Bella").trim())?MLOGO:esc(window.LOJA_NOME||"Bella")+'<span class="dot">.</span>'}</span>
   <button class="m-state ${r.online?"on":""}" data-act="online">${r.online?"Trabalhando":"Parado"}</button><button class="m-out" data-act="logout" aria-label="Sair">Sair</button></header>
   <main class="m-main">${b}</main>
   <footer class="m-foot"><div><small>Hoje</small><b>${doneT} ${doneT===1?"entrega":"entregas"}</b></div><div><small>A receber</small><b>${brl(earned(r.id))}</b></div><div><small>Devolver à loja</small><b>${brl(cashHeld(r.id))}</b></div></footer></div>`}
'''
MIC = {
 'moto': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
 'fone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>'}
rep('/* ----- App do entregador (TMS) ----- */', MOTO_JS.replace('__LOGO__', json.dumps(logo)) + 'const MIC=' + json.dumps(MIC) + ';\n/* ----- App do entregador (TMS) ----- */')

# ---------- cozinha: cartões grandes, legíveis de longe ----------
KDS = r'''function vCozinha(){const L=S.orders.filter(o=>o.status==="producao").sort((a,b)=>a.t-b.t),wait=S.orders.filter(o=>o.status==="novo").length;
  const tipo=o=>o.type==="delivery"?"Entrega":o.type==="retirada"?"Retirada":o.type==="mesa"?"Mesa "+esc(o.mesa):"Balcão";
  const add=a=>{const i=a.indexOf(": ");return i>0?`<li><small>${esc(a.slice(0,i).replace(/^Escolha (a |o )?/i,"").replace(/^./,c=>c.toUpperCase()))}</small><b>${esc(a.slice(i+2))}</b></li>`:`<li><small>Extra</small><b>${esc(a)}</b></li>`};
  return`<div class="hd"><div><h1 class="t">Cozinha</h1><p class="sub">${L.length} em produção${wait?` · <b>${wait} esperando aceite no balcão</b>`:""}</p></div><span class="sp"></span><button class="btn" data-act="kfull">Tela cheia</button></div>
  <div class="kds">${L.map((o,i)=>`<article class="kc ${i===0?"first":""}"><header><span class="num">#${o.num??"…"}</span><span class="ktype">${tipo(o)}</span><span class="tm" data-t="${o.t}"></span></header>
   <div class="kbody">${o.items.map(it=>`<div class="kit"><p class="kname"><span class="kq">${it.qty}×</span>${esc(it.name)}</p>${it.adds.length?`<ul>${it.adds.map(add).join("")}</ul>`:""}</div>`).join("")}
   ${o.obs?`<p class="kobs"><small>Observação</small>${esc(o.obs)}</p>`:""}</div>
   <footer><button class="btn ghost kpr" data-act="print" data-id="${o.id}" aria-label="Imprimir nota">Nota</button><button class="btn red big" data-act="ready" data-id="${o.id}">Pronto</button></footer></article>`).join("")||`<p class="empty kempty">Nenhum prato em produção agora.</p>`}</div>`}'''
s = re.sub(r'function vCozinha\(\)\{.*?`<p class="empty">Nenhum prato em produção agora</p>`\}</div>`\}', lambda m: KDS, s, count=1, flags=re.S)
assert 'kfull' in s
rep('    case"online":', '    case"kfull":{const el=document.documentElement;document.fullscreenElement?document.exitFullscreen():el.requestFullscreen&&el.requestFullscreen().catch(()=>{});document.body.classList.toggle("kfull");return}\n    case"online":')

# ---------- nota do pedido ----------
NOTA = r'''function comanda(o){const m=document.createElement("div");m.className="modal";const nm=window.LOJA_NOME||S.store.name||"Bella",dt=new Date(o.t);
  const pay={pix:"Pix",cartao:"Cartão",dinheiro:"Dinheiro"}[o.pay]||o.pay;
  m.innerHTML=`<div class="nota-wrap"><div class="comanda nota">
   <div class="n-logo">${MLOGO}</div>${/^bella$/i.test(nm.trim())?"":`<p class="n-store">${esc(nm)}</p>`}<p class="n-sub">${esc(S.store.addr||"")}</p>
   <div class="n-big"><span>Pedido</span><b>#${o.num??"…"}</b></div>
   <p class="n-meta">${dt.toLocaleDateString("pt-BR")} · ${hhmm(o.t)} · ${esc(o.src||"")} · ${o.type==="delivery"?"Entrega":o.type==="retirada"?"Retirada":o.type==="mesa"?"Mesa "+esc(o.mesa):"Balcão"}</p>
   <hr><table class="n-items">${o.items.map(i=>`<tr><td class="nq">${i.qty}×</td><td><b>${esc(i.name)}</b>${i.adds.length?i.adds.map(a=>`<br><small>${esc(a)}</small>`).join(""):""}${i.note?`<br><small>Obs: ${esc(i.note)}</small>`:""}</td><td class="v">${brl(i.price*i.qty)}</td></tr>`).join("")}</table>
   <hr><table class="n-tot"><tr><td>Subtotal</td><td>${brl(o.sub)}</td></tr>${o.desc?`<tr><td>Desconto${o.cupom?" · "+esc(o.cupom):""}</td><td>− ${brl(o.desc)}</td></tr>`:""}${o.fee?`<tr><td>Entrega</td><td>${brl(o.fee)}</td></tr>`:""}<tr class="ntt"><td>Total</td><td>${brl(total(o))}</td></tr><tr><td>Pagamento</td><td>${pay}${o.pay==="dinheiro"&&o.troco?` · troco p/ ${brl(o.troco)}`:""}</td></tr></table>
   ${o.obs?`<p class="n-obs"><b>Observação</b><br>${esc(o.obs)}</p>`:""}
   <hr><p class="n-cli"><b>${esc(o.cliente||"")}</b>${o.fone?`<br>${esc(o.fone)}`:""}${o.type==="delivery"?`<br>${esc(o.addr||"")}${o.bairro?" · "+esc(o.bairro):""}`:""}</p>
   ${o.type==="delivery"&&o.code?`<p class="n-code">Código de entrega <b>${o.code}</b></p>`:""}
   <p class="n-end"><b>Grazie!</b><br>Massa fresca, feita hoje.</p></div>
   <div class="acts"><button class="btn" data-x>Fechar</button><button class="btn red" data-p>Imprimir</button></div></div>`;
  m.addEventListener("click",e=>{if(e.target===m||e.target.closest("[data-x]"))m.remove();if(e.target.closest("[data-p]"))window.print()});document.body.appendChild(m)}'''
s = re.sub(r'function comanda\(o\)\{.*?document\.body\.appendChild\(m\)\}', lambda m: NOTA, s, count=1, flags=re.S)
assert 'n-logo' in s

CSS = r'''
/* ===== motoboy ===== */
body.moto{background:var(--bg);font-size:17px}
body.moto .toast{top:86px;bottom:auto}
.m-wrap{min-height:100dvh;display:flex;flex-direction:column;max-width:560px;margin:0 auto}
.m-top{position:sticky;top:0;z-index:5;display:flex;align-items:center;gap:10px;padding:12px 16px;background:rgba(247,241,225,.88);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);border-bottom:1px solid var(--line)}
.m-logo{flex:1;font-family:"Hanken Grotesk",sans-serif;font-weight:700;font-size:22px;letter-spacing:-.03em;color:var(--fg)}.m-logo svg{height:26px;width:auto;display:block}
.m-state{min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);font-weight:600;font-size:15px;display:inline-flex;align-items:center;gap:8px}
.m-state::before{content:"";width:10px;height:10px;border-radius:9px;background:var(--muted)}.m-state.on::before{background:var(--ok)}
.m-out{min-height:44px;padding:0 12px;border:0;background:none;color:var(--muted);font-weight:600}
.m-main{flex:1;padding:16px 16px 24px}
.m-step{font-size:14px;font-weight:600;color:var(--muted);letter-spacing:.04em;text-transform:uppercase;margin:4px 2px 10px}
.m-card{background:var(--card);border-radius:16px;padding:20px;box-shadow:0 1px 2px rgba(63,18,29,.06)}
.m-num{font-weight:600;color:var(--accent-text);font-size:15px}
.m-card h2{font-family:"Hanken Grotesk",sans-serif;font-weight:600;font-size:30px;letter-spacing:-.02em;line-height:1.1;margin-top:2px}
.m-addr{font-size:20px;line-height:1.35;margin-top:8px;font-weight:500}.m-addr span{color:var(--muted);font-size:17px}
.m-obs{margin-top:12px;background:var(--ice);border-radius:10px;padding:10px 12px;font-size:16px;font-weight:500}
.m-pay{margin-top:14px;border-radius:12px;padding:14px 16px;background:var(--fg);color:var(--bg);display:grid;gap:2px}
.m-pay small{font-size:14px;color:var(--ice);font-weight:600}.m-pay b{font-family:"Hanken Grotesk",sans-serif;font-size:30px;font-weight:600}.m-pay span{font-size:15px;font-weight:600;color:var(--ice)}
.m-pay.pix{background:rgba(47,107,63,.14);color:var(--fg)}.m-pay.pix small{color:var(--ok)}
.m-two{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}
.m-btn{display:flex;align-items:center;justify-content:center;gap:8px;min-height:60px;border-radius:12px;border:1px solid var(--line);background:var(--bg);color:var(--fg);font-weight:600;font-size:17px;text-decoration:none;text-align:center;padding:0 10px}
.m-btn svg{width:22px;height:22px;flex:none}
.m-big{display:block;width:100%;min-height:72px;margin-top:16px;border-radius:14px;border:0;font-size:21px;font-weight:600}
.m-go{background:var(--accent);color:var(--fg);border-color:var(--accent)}
.m-btn,.m-big,.m-state{transition:transform .12s}.m-btn:active,.m-big:active,.m-state:active{transform:scale(.96)}
.m-lbl{display:block;margin-top:18px;font-weight:600;font-size:17px}
.m-code{display:block;width:100%;margin-top:8px;height:76px;border-radius:14px;border:2px solid var(--fg);background:var(--card);text-align:center;font:600 40px "Hanken Grotesk",sans-serif;letter-spacing:.4em;color:var(--fg)}
.m-prob{margin-top:18px}.m-prob summary{min-height:44px;display:flex;align-items:center;justify-content:center;font-weight:600;color:var(--muted);cursor:pointer;list-style:none}
.m-row{display:flex;gap:12px;align-items:center;padding:14px 4px;border-bottom:1px solid var(--line);font-size:17px}.m-row span{flex:1}.m-row em{font-style:normal;font-weight:600}
.m-pick{display:flex;gap:12px;align-items:center;background:var(--card);border-radius:14px;padding:14px;margin-bottom:10px}
.m-pick>div{flex:1;display:grid}.m-pick b{font-size:19px}.m-pick span{color:var(--muted);font-size:15px}.m-pick .m-btn{min-width:110px}
.m-off{text-align:center;padding:48px 8px}.m-off h2{font-family:"Hanken Grotesk",sans-serif;font-weight:600;font-size:32px;letter-spacing:-.02em}.m-off p{color:var(--muted);margin-top:8px;font-size:17px}
.m-foot{position:sticky;bottom:0;display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:12px 16px max(12px,env(safe-area-inset-bottom));background:var(--fg);color:var(--bg)}
.m-foot small{display:block;font-size:12px;color:var(--ice);font-weight:600}.m-foot b{font-size:16px;font-weight:600}

/* ===== cozinha: legível de longe ===== */
.kds{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:18px;align-items:start}
.kc{padding:0;border-radius:16px;overflow:hidden;border:1px solid var(--line);background:var(--card);display:flex;flex-direction:column}
.kc.first{border:2px solid var(--accent);box-shadow:0 10px 30px -14px rgba(240,60,34,.6)}
.kc header{display:flex;align-items:center;gap:12px;padding:14px 18px;background:var(--fg);color:var(--bg)}
.kc .num{font-family:"Hanken Grotesk",sans-serif;font-weight:700;font-size:40px;line-height:1;color:var(--bg)!important;letter-spacing:-.03em}
.kc.first header{background:var(--accent);color:var(--fg)}.kc.first .num{color:var(--fg)!important}
.ktype{font-weight:600;font-size:16px;padding:6px 12px;border-radius:999px;background:rgba(247,241,225,.16)}
.kc.first .ktype{background:rgba(63,18,29,.14)}
.kc .tm{margin-left:auto;font-size:24px;font-weight:700;color:inherit}.kc .tm.late{color:var(--ice)}.kc.first .tm.late{color:var(--fg)}
.kbody{padding:16px 18px;display:grid;gap:16px}
.kit+.kit{border-top:2px dashed var(--line);padding-top:16px}
.kname{font-family:"Hanken Grotesk",sans-serif;font-weight:600;font-size:28px;line-height:1.15;letter-spacing:-.02em}
.kq{display:inline-block;min-width:52px;margin-right:6px;color:var(--accent-text)}
.kc ul{list-style:none;padding:0;margin:10px 0 0;border:0;display:grid;gap:6px;font-size:20px;font-weight:500}
.kc ul li{display:flex;gap:10px;align-items:baseline}.kc ul small{min-width:120px;font-size:15px;color:var(--muted);font-weight:600}.kc ul b{font-weight:600}
.kobs{margin:0;background:var(--ice);color:var(--fg);border-radius:12px;padding:12px 14px;font-size:20px;font-weight:600}.kobs small{display:block;font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.kc footer{display:flex;gap:10px;padding:0 18px 18px}.kc footer .big{flex:1;min-height:64px;font-size:22px;margin:0}.kc .kpr{min-height:64px;padding:0 18px}
.kempty{font-size:22px;padding:60px 0}
body.kfull nav,body.kfull .top{display:none}body.kfull .wrap{grid-template-columns:1fr}body.kfull main{padding:20px}
@media (min-width:1600px){.kds{grid-template-columns:repeat(auto-fill,minmax(400px,1fr))}}

/* ===== nota do pedido ===== */
.nota-wrap{display:grid;gap:12px;justify-items:center;max-height:92dvh;overflow:auto}
.nota-wrap .acts{display:flex;gap:8px;position:sticky;bottom:0;padding:8px;background:rgba(63,18,29,.6);border-radius:12px}
.comanda.nota{width:320px;background:#fff;color:#000;padding:22px 18px;font:13px/1.45 "Inter",sans-serif;border-radius:4px;box-shadow:0 20px 50px -20px rgba(0,0,0,.5)}
.nota .n-logo{display:flex;justify-content:center;color:#000}.nota .n-logo svg{width:170px;height:auto}
.nota .n-store{text-align:center;font-weight:600;margin-top:6px}.nota .n-sub{text-align:center;font-size:11px;margin-top:2px}
.nota .n-big{display:flex;justify-content:center;align-items:baseline;gap:8px;margin-top:14px;border:2px solid #000;border-radius:8px;padding:6px}
.nota .n-big span{font-size:12px;text-transform:uppercase;letter-spacing:.12em;font-weight:600}.nota .n-big b{font:700 34px "Hanken Grotesk",sans-serif;letter-spacing:-.02em}
.nota .n-meta{text-align:center;font-size:11.5px;margin-top:6px}
.nota hr{border:0;border-top:1px dashed #000;margin:12px 0}
.nota table{width:100%;border-collapse:collapse}.nota td{vertical-align:top;padding:3px 0}
.nota .nq{width:30px;font-weight:700}.nota .v{text-align:right;white-space:nowrap;padding-left:8px}.nota small{font-size:11.5px}
.nota .n-tot td:last-child{text-align:right}.nota .n-tot .ntt td{font:700 18px "Hanken Grotesk",sans-serif;padding-top:6px}
.nota .n-obs{margin-top:10px;border:1px solid #000;border-radius:6px;padding:8px}
.nota .n-code{margin-top:10px;text-align:center}.nota .n-code b{font:700 22px "Hanken Grotesk",sans-serif;letter-spacing:.2em;margin-left:6px}
.nota .n-end{text-align:center;margin-top:14px;font-size:12px}.nota .n-end b{font:700 22px "Hanken Grotesk",sans-serif}
@media print{@page{size:80mm auto;margin:3mm}body *{visibility:hidden}.comanda,.comanda *{visibility:visible}.modal{position:static;background:none;padding:0}.comanda.nota{position:absolute;left:0;top:0;width:74mm;box-shadow:none;padding:0}.nota-wrap .acts{display:none}}
'''
s = s.replace('@media print{body *{visibility:hidden}.comanda,.comanda *{visibility:visible}.comanda{position:absolute;left:0;top:0}.comanda .acts{display:none}}', '')
s = s.replace('</style>', CSS + '</style>', 1)
open(p, 'w').write(s); print('ok')

v = os.path.join(R, 'vercel.json'); j = json.load(open(v))
if not any('motoboy' in r['source'] for r in j['rewrites']):
    j['rewrites'] = [{"source": "/motoboy", "destination": "/admin"}, {"source": "/:loja([a-z0-9-]{2,40})/motoboy", "destination": "/admin"}] + j['rewrites']
    open(v, 'w').write(json.dumps(j, indent=2, ensure_ascii=False) + '\n')
