import json
d='/tmp/claude-0/-home-user-belladelivery/6ffdf756-b564-5b03-8052-e6d54594aaf4/scratchpad/deck/project/'
B=lambda i:'/_blob/'+i
s1=f'''<section id="icone-app" class="dark" data-transition="fade">
<p class="kicker ice">14 · Ícone</p><h2 class="on">O ícone é o próprio nome.</h2>
<div style="display:flex;gap:64px;align-items:flex-end;margin-top:48px">
<img src="{B('16da2b46c1a4c463f39e328c45eff2f6')}" alt="Ícone do app vinho" style="width:440px;height:440px">
<img src="{B('3d08c4b3dd317d34addc68f0d5e3ae06')}" alt="Ícone do app claro" style="width:280px;height:280px">
<div style="width:560px"><p class="on">Bella. inteira, com o ponto. Sem símbolo separado: o nome é curto o bastante para caber no ícone e ser lido no celular.</p><p class="small" style="margin-top:24px">Vinho com tomate e ponto off-white é o principal. Claro para fundos escuros e favicon.</p></div></div>
<aside>A cursiva saiu.</aside>
</section>
'''
s2=f'''<section id="aplicacoes" class="light" data-transition="fade">
<p class="kicker">15 · Aplicações</p><h2>Na sacola, no adesivo, no papel.</h2>
<div style="display:flex;gap:40px;margin-top:32px;align-items:center">
<img src="{B('d69d9fdb39cdfe9b5635c43419e79868')}" alt="Adesivo Be." style="width:320px;height:320px">
<img src="{B('373754c289415f83990ade2d4579a875')}" alt="Adesivo Be. vinho" style="width:220px;height:220px">
<img src="{B('e8b4fc180fcb91639f1a9220807d9f2e')}" alt="Adesivo Grazie" style="width:220px;height:220px">
<img src="{B('8eb88c86f3381d191595628967e72be3')}" alt="Estampa" style="width:420px;height:280px;border-radius:16px">
</div>
<div style="display:flex;gap:40px;margin-top:40px">
<img src="{B('a0b7afabd7861b7ff908b3fbb1b98904')}" alt="Lacre vinho" style="width:812px;height:209px">
<img src="{B('3381b4b1187c6ecbe9a753f83ec663e8')}" alt="Lacre tomate" style="width:812px;height:209px"></div>
<p class="small" style="margin-top:24px">Adesivo “Be.” fecha a caixa · lacre dobra sobre a boca da sacola e rasga no picote · estampa para papel de embrulho e fita.</p>
<aside></aside>
</section>
'''
open(d+'slides/icone-app.html','w').write(s1);open(d+'slides/aplicacoes.html','w').write(s2)
j=json.load(open(d+'deck.json'));o=j['order']
if 'icone-app' not in o:
  i=o.index('fotos');o[i:i]=['icone-app','aplicacoes']
json.dump(j,open(d+'deck.json','w'),ensure_ascii=False,indent=1)
