import json
B=lambda d,w=3:{"tone":"cut","type":"path","d":d,"bar":w}
F=lambda d:{"tone":"ink","type":"path","d":d}
C=lambda cx,cy,r,t="ink":{"tone":t,"type":"circle","cx":cx,"cy":cy,"r":r}
R=lambda x,y,w,h,rx,t="ink":{"tone":t,"type":"rect","x":x,"y":y,"width":w,"height":h,"rx":rx}
I=[]
def add(n,l,g,s,tags=[]): I.append({"name":n,"label":l,"group":g,"tags":tags,"shapes":s})
# prato de espaguete (frontal, monte com voltas recortadas + garfo enrolado)
K=lambda d,w=3.2:{"tone":"ink","type":"path","d":d,"bar":w}
add("espaguete","Espaguete","massas",[
 K("M9 37a23 20 0 0 1 46 0",3),
 K("M15 37a17 14 0 0 1 34 0",3),
 K("M19 37a9 9 0 0 1 18 0",3),
 K("M23 37a5 5 0 0 1 10 0",3),
 B("M27 37a9 9 0 0 1 18 0",7),B("M31 37a5 5 0 0 1 10 0",7),
 K("M27 37a9 9 0 0 1 18 0",3),
 K("M31 37a5 5 0 0 1 10 0",3),
 K("M4 41c0-2 12-3 28-3s28 1 28 3c0 6-12 9-28 9S4 47 4 41z",3),
 K("M14 45c5 2 11 3 18 3s13-1 18-3",2.6),
 K("M24 53h16",3.4),
])
add("penne","Penne","massas",[
 F("M8 48 36 12c2-2 5-2 7 0l12 9c2 2 2 5 0 7L28 58c-2 2-5 2-7 0L8 52z"),
 B("M18 44l12 9"),B("M25 35l13 9"),B("M32 26l13 9"),B("M39 18l11 8")])
add("farfalle","Farfalle","massas",[
 F("M32 32 11 15c-3-2-5 0-6 3-2 9-2 19 0 28 1 3 3 5 6 3z"),
 F("M32 32l21-17c3-2 5 0 6 3 2 9 2 19 0 28-1 3-3 5-6 3z"),
 R(26,22,12,20,5),
 B("M13 22c3 6 3 14 0 20"),B("M51 22c-3 6-3 14 0 20"),B("M30 27v10",2.6),B("M34 27v10",2.6)])
add("rigatoni","Rigatoni","massas",[
 F("M16 12h32l-3 40H19z"), {"tone":"ink","type":"ellipse","cx":32,"cy":12,"rx":16,"ry":5},
 {"tone":"cut","type":"ellipse","cx":32,"cy":12,"rx":9,"ry":2.4},
 B("M25 20l1 28"),B("M32 20v29"),B("M39 20l-1 28")])
add("ravioli","Ravioli","massas",[
 R(10,10,44,44,3)]+[C(x,y,3.2) for x,y in [(10+i*8.8,10) for i in range(6)]+[(10+i*8.8,54) for i in range(6)]+[(10,10+i*8.8) for i in range(1,5)]+[(54,10+i*8.8) for i in range(1,5)] for k in [0]]+[B("M18 18h28v28H18z",2.6), C(32,32,5,"cut")])
add("fusilli","Fusilli","massas",[
 R(22,6,20,52,10),
 B("M22 14l20 7"),B("M22 24l20 7"),B("M22 34l20 7"),B("M22 44l20 7")])
add("tomate","Tomate","ingredientes",[
 F("M32 18c13 0 23 8 23 20S45 58 32 58 9 50 9 38s10-20 23-20z"),
 F("M32 24 20 17l9 0 3-9 3 9h9z"),
 B("M17 37c0-6 4-11 10-12")])
add("manjericao","Manjericão","ingredientes",[
 F("M32 58C10 50 8 24 32 6c24 18 22 44 0 52z"),
 B("M32 54V14"),B("M32 26l-8-5",2.6),B("M32 36l9-6",2.6),B("M32 45l-8-5",2.6)])
add("alho","Alho","ingredientes",[
 F("M32 6c3 6 4 9 8 13 10 7 15 14 15 23 0 11-10 16-23 16S9 53 9 42c0-9 5-16 15-23 4-4 5-7 8-13z"),
 B("M32 24v30"),B("M22 30c-4 6-4 16 2 22"),B("M42 30c4 6 4 16-2 22")])
add("queijo","Queijo","ingredientes",[
 F("M6 40 44 14c2-1 3-1 4 0l12 25z"), R(6,40,54,12,3),
 C(38,31,3.5,"cut"),C(26,35,2.4,"cut"),C(48,34,2,"cut"),C(18,47,2.4,"cut"),C(44,46,3,"cut")])
add("pimenta","Picante","ingredientes",[
 F("M44 16c6 2 10 7 9 14-2 14-16 26-38 28-3 0-4-3-1-4 14-6 20-16 22-28 1-7 3-10 8-10z"),
 F("M44 17c0-5 2-9 6-11l2 2c-3 2-4 5-4 9z"),
 B("M47 24c1 4 0 9-3 14")])
add("garfo","Garfo","utensilios",[
 F("M20 6h4v14h3V6h4v14h3V6h4v16c0 6-4 9-7 10l1 24c0 3-2 5-4 5s-4-2-4-5l1-24c-3-1-5-4-5-10z")])
add("bebida","Refrigerante","bebidas",[
 F("M18 12c0-2 2-4 4-4h20c2 0 4 2 4 4l-2 4v32l2 4c0 2-2 4-4 4H22c-2 0-4-2-4-4l2-4V16z"),
 B("M21 22h22"),B("M21 44h22"),B("M27 29c4-2 6 2 10 0",2.6),B("M27 36c4-2 6 2 10 0",2.6)])
add("sacola","Sacola","entrega",[
 F("M10 22h44l-3 34c0 2-2 4-4 4H17c-2 0-4-2-4-4z"),
 {"tone":"ink","type":"path","d":"M23 23v-5a9 9 0 0 1 18 0v5","bar":4},
 B("M22 38c4 5 16 5 20 0")])
# Moto: scooter lateral, baú atrás, guidão à frente
add("moto","Moto de entrega","entrega",[
 R(5,12,22,17,3),
 F("M5 33c0-2 2-3 4-3h18c3 0 5 2 5 5v5h9l6-22h5l-6 26c-1 3-3 4-6 4H24c0-6-5-10-10-10S5 42 4 46c-1-4 0-9 1-13z"),
 F("M44 15h11c1 0 2 1 2 2s-1 2-2 2H44z"),
 C(14,48,9), C(50,48,9), F("M43 38l5-2 5 12-5 2z"),
 C(14,48,3.4,"cut"), C(50,48,3.4,"cut"),
 B("M10 20h12",2.8)])
add("quentinho","Quentinho","entrega",[
 F("M6 34h52c0 13-11 22-26 22S6 47 6 34z"), R(22,54,20,5,2.5),
 B("M11 38c8 4 34 4 42 0"),
 {"tone":"ink","type":"path","d":"M22 28c-4-4 4-8 0-14M32 28c-4-4 4-8 0-14M42 28c-4-4 4-8 0-14","bar":4}])
json.dump({"package":{"name":"bella-icones","version":"0.1.0"},"framework":"svg","style":"./icon-style.json","icons":I},open("icons.json","w"),ensure_ascii=False,indent=1)
