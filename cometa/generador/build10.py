import asyncio, os, math, random
from playwright.async_api import async_playwright
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read().split("pieces = {}")[0]
exec(src)

# Semana 10 (21-27 dic 2026): ticket/recibo largo con borde dentado, cuenta regresiva con eco tipografico,
# caja de regalo con mono, reloj de 24 horas radial, esfera navidena con el logo, boleto dorado con perforacion, cuaderno con espiral
P = {}

# 1 LUN (Hipotesis A: OBJETO FISICO protagonista) recibo largo
W, H = 500, 790
teeth = ''.join(f'{x},{H-0 if (i%2) else H-22}' for i, x in enumerate(range(0, W+1, 20)))
poly = f"0 0, {W} 0, " + ', '.join(f"{x} {H if (i%2) else H-22}" for i, x in reversed(list(enumerate(range(0, W+1, 20))))) 
def row(a, b, hl=False):
    c = 'color:#E08A2E;' if hl else ''
    return f'<div style="display:flex;justify-content:space-between;align-items:baseline;font-weight:600;font-size:34px;{c}"><span>{a}</span><span style="flex:1;border-bottom:4px dotted rgba(15,33,68,.35);margin:0 10px;position:relative;top:-8px"></span><span style="font-weight:800">{b}</span></div>'
bars = ''.join(f'<div style="width:{w}px;height:70px;background:#0F2144;margin-right:{g}px"></div>' for w, g in [(6,5),(3,8),(10,4),(4,6),(8,5),(3,9),(12,4),(5,6),(7,5),(3,7),(9,5),(4,8),(6,4),(11,6),(3,5),(8,7)])
P['1-lunes-ticket'] = ('post', fx(1080,1350,401,700,700,60) + f"""
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · asistente legal</span></div>
<h1 class="abs" style="left:52px;top:140px;font-size:128px;letter-spacing:-5px;line-height:.92">Sin<br><span class="or">inventar.</span></h1>
<div style="position:absolute;z-index:6;left:556px;top:380px;width:{W}px;height:{H}px;transform:rotate(4deg);filter:drop-shadow(0 40px 50px rgba(0,0,0,.55))">
 <div style="width:{W}px;height:{H}px;background:linear-gradient(180deg,#F8F4EA,#EDE6D3);clip-path:polygon({poly});color:#0F2144;padding:44px 40px">
  <div style="text-align:center;font-weight:800;font-size:46px;letter-spacing:6px">RECIBO · LEXA</div>
  <div style="text-align:center;font-weight:600;font-size:24px;letter-spacing:3px;opacity:.6;margin-bottom:26px">CONSULTA LEGAL</div>
  <div style="border-top:4px dashed rgba(15,33,68,.4);margin:10px 0 26px"></div>
  <div style="display:flex;flex-direction:column;gap:22px">
   {row('Preguntas','1')}
   {row('Artículos citados','✓')}
   {row('Artículos inventados','0',True)}
   {row('Consultas guardadas','0',True)}
  </div>
  <div style="border-top:4px dashed rgba(15,33,68,.4);margin:34px 0 22px"></div>
  <div style="text-align:center;font-weight:800;font-size:40px;line-height:1.1">GRACIAS<br>POR PREGUNTAR</div>
  <div style="display:flex;justify-content:center;margin-top:34px">{bars}</div>
 </div>
</div>
<img class="edu" src="edu-cut.webp" style="left:-70px;bottom:150px;height:680px;z-index:7">
<div style="position:absolute;z-index:9;left:56px;top:450px"><span class="btn" style="font-size:32px;display:block;line-height:1.2;padding:16px 28px">Escribe <b>LEXA</b><br>al 0961228420</span></div>
""" + band())

# 2 MAR (Hipotesis B: NUMERO GIGANTE) cuenta regresiva con eco tipografico
ecos = ''.join(f'<div style="position:absolute;left:{-i*46}px;top:{-i*0}px;font-weight:800;font-size:820px;line-height:.8;letter-spacing:-30px;color:transparent;-webkit-text-stroke:3px rgba(242,181,68,{0.62-i*0.12});z-index:{3-i}">3</div>' for i in range(1,5))
P['2-martes-cuenta'] = ('post', fx(1080,1350,411,640,640,60) + f"""
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · antes de Navidad</span></div>
<div style="position:absolute;z-index:3;left:380px;top:70px;width:700px;height:700px">
 {ecos}
 <div style="position:absolute;left:0;top:0;font-weight:800;font-size:820px;line-height:.8;letter-spacing:-30px;background:linear-gradient(180deg,#F7C25E,#E08A2E 70%,#B86A18);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 60px rgba(224,138,46,.55));z-index:4">3</div>
</div>
<h1 class="abs" style="left:52px;top:700px;font-size:104px;letter-spacing:-4px;line-height:.95;width:640px">días para<br><span class="or">Navidad.</span></h1>
<div class="abs" style="left:56px;top:925px;font-size:42px;font-weight:700;width:520px;line-height:1.2">Deja cada caso<br><span class="gold">con su artículo.</span></div>
<img class="edu" src="edu-cut.webp" style="right:-60px;bottom:150px;height:930px;z-index:8">
<div style="position:absolute;z-index:9;left:56px;top:1075px"><span class="btn" style="font-size:34px;display:block;line-height:1.2">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band())

# 3 MIE story (Star Studio, bots) caja de regalo con mono
P['3-miercoles-story-regalo'] = ('story', fx(1080,1920,421,540,1100,70) + """
<div class="abs" style="left:56px;top:96px"><span class="tag">Star Studio · bots de WhatsApp</span></div>
<h1 class="abs" style="left:52px;top:180px;font-size:132px;letter-spacing:-5px;line-height:.95">Regala a tu<br>negocio un bot<br><span class="or">que responde.</span></h1>
<img class="edu" src="edu-cut.webp" style="left:300px;top:620px;height:800px;z-index:4">
<div style="position:absolute;z-index:3;left:140px;top:860px;width:800px;height:560px;border-radius:50%;background:radial-gradient(circle,rgba(242,181,68,.75),rgba(224,138,46,.2) 55%,transparent 72%);filter:blur(30px)"></div>
<div style="position:absolute;z-index:6;left:210px;top:1040px;width:660px;height:380px;border-radius:26px;background:linear-gradient(135deg,#2f5aa6,#1b3566 70%);box-shadow:0 50px 80px rgba(0,0,0,.6),inset 0 0 0 3px rgba(255,255,255,.08)">
 <div style="position:absolute;left:285px;top:0;width:90px;height:100%;background:linear-gradient(90deg,#C9731A,#F5B54C 40%,#E08A2E)"></div>
</div>
<div style="position:absolute;z-index:7;left:180px;top:950px;width:720px;height:120px;border-radius:24px;background:linear-gradient(135deg,#3a68b8,#234680 70%);box-shadow:0 30px 50px rgba(0,0,0,.5),inset 0 0 0 3px rgba(255,255,255,.1)">
 <div style="position:absolute;left:315px;top:0;width:90px;height:100%;background:linear-gradient(90deg,#C9731A,#F5B54C 40%,#E08A2E)"></div>
</div>
<div style="position:absolute;z-index:8;left:304px;top:790px;width:180px;height:180px;border:44px solid #E08A2E;border-radius:50% 50% 8% 50%;transform:rotate(-10deg);box-shadow:0 0 40px rgba(224,138,46,.5),inset 0 0 20px rgba(0,0,0,.2)"></div>
<div style="position:absolute;z-index:8;left:596px;top:790px;width:180px;height:180px;border:44px solid #F2B544;border-radius:50% 50% 50% 8%;transform:rotate(10deg);box-shadow:0 0 40px rgba(224,138,46,.5),inset 0 0 20px rgba(0,0,0,.2)"></div>
<div style="position:absolute;z-index:9;left:490px;top:900px;width:100px;height:90px;border-radius:30px;background:linear-gradient(180deg,#F7C25E,#C9731A)"></div>
<div style="position:absolute;z-index:9;left:56px;top:1455px"><span class="btn" style="font-size:34px;display:block;padding:14px 30px">Escríbeme al 0961228420</span></div>
""" + band(210))

# 4 JUE post (Star Studio, Nochebuena) reloj radial de 24 horas
segs = []
cx, cy, R0, R1 = 540, 800, 270, 380
for i in range(24):
    a0 = math.radians(i*15 - 90 + 1.6); a1 = math.radians((i+1)*15 - 90 - 1.6)
    p = lambda r, a: f'{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}'
    d = f'M{p(R0,a0)} L{p(R1,a0)} A{R1},{R1} 0 0 1 {p(R1,a1)} L{p(R0,a1)} A{R0},{R0} 0 0 0 {p(R0,a0)} Z'
    col = '#F2B544' if i % 2 == 0 else '#E08A2E'
    segs.append(f'<path d="{d}" fill="{col}" opacity="{0.95 if i%6 else 1}"/>')
lbl = ''.join(f'<text x="{cx+432*math.cos(math.radians(h*15-90)):.0f}" y="{cy+432*math.sin(math.radians(h*15-90))+16:.0f}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="44" fill="#F5F1E8">{h}</text>' for h in (0,6,12,18))
P['4-jueves-reloj'] = ('post', fx(1080,1350,431,540,780,40) + f"""
<div class="abs" style="left:56px;top:70px"><span class="tag">Star Studio · Nochebuena</span></div>
<svg class="abs" style="left:0;top:0;z-index:3" width="1080" height="1350" viewBox="0 0 1080 1350"><defs><filter id="rg" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="22"/></filter></defs>
<g filter="url(#rg)" opacity=".7">{''.join(segs)}</g>{''.join(segs)}{lbl}</svg>
<div style="position:absolute;z-index:4;left:310px;top:570px;width:460px;height:460px;border-radius:50%;background:radial-gradient(circle at 50% 35%,#35599f,#1b3566 70%);border:10px solid #0F2144"></div>
<img class="edu" src="edu-cut.webp" style="left:320px;top:480px;height:720px;z-index:6">
<h1 class="abs" style="left:52px;top:140px;font-size:96px;letter-spacing:-4px;line-height:.95">Hoy es <span class="or">Nochebuena.</span></h1>
<div class="abs" style="left:56px;top:262px;z-index:9;font-size:46px;font-weight:700;line-height:1.15">24 horas, <span class="or">tu bot atiende.</span></div>
<div style="position:absolute;z-index:9;left:56px;top:1100px"><span class="btn" style="font-size:30px;display:block;padding:14px 26px">Escríbeme al 0961228420</span></div>
""" + band())

# 5 VIE post (Edu Star + Star Studio, Navidad) esfera navidena con el logo
stripes = ''.join(f'<div style="position:absolute;left:{-300+i*90}px;top:-100px;width:44px;height:900px;background:rgba(245,241,232,.14);transform:rotate(28deg)"></div>' for i in range(14))
P['5-viernes-navidad'] = ('post', fx(1080,1350,441,540,600,60) + f"""
<div style="position:absolute;z-index:3;left:326px;top:0;width:6px;height:230px;background:#F2B544"></div>
<div style="position:absolute;z-index:4;left:276px;top:208px;width:106px;height:54px;border-radius:12px 12px 6px 6px;background:linear-gradient(180deg,#F7C25E,#B86A18)"></div>
<div style="position:absolute;z-index:3;left:-20px;top:232px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(224,138,46,.55),transparent 68%);filter:blur(30px)"></div>
<div style="position:absolute;z-index:4;left:40px;top:250px;width:580px;height:580px;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 35% 30%,#4a76c8,#1b3566 55%,#0F2144);box-shadow:0 40px 70px rgba(0,0,0,.55),inset -30px -40px 80px rgba(0,0,0,.45)">
 {stripes}
 <img src="logo-star-icon.png" style="position:absolute;left:150px;top:150px;width:280px;filter:drop-shadow(0 0 30px rgba(242,181,68,.7))">
 <div style="position:absolute;left:70px;top:44px;width:200px;height:110px;border-radius:50%;background:linear-gradient(180deg,rgba(255,255,255,.55),rgba(255,255,255,0));transform:rotate(-28deg)"></div>
</div>
<h1 class="abs" style="left:52px;top:830px;font-size:116px;letter-spacing:-5px;line-height:.92">Feliz<br><span class="or">Navidad.</span></h1>
<div class="abs" style="left:56px;top:1075px;font-size:38px;font-weight:700;width:520px;line-height:1.15">Gracias por<br>estar aquí.</div>
<img class="edu" src="edu-cut.webp" style="right:-70px;bottom:150px;height:1010px;z-index:7">
<div style="position:absolute;z-index:9;left:520px;top:1030px;display:none"></div>
""" + band())

# 6 SAB story (Lexa, vigencia pendiente) boleto dorado con perforacion
tkt_bars = ''.join(f'<div style="width:{w}px;height:110px;background:#0F2144;margin-right:{g}px"></div>' for w, g in [(8,6),(4,9),(12,5),(5,7),(9,6),(4,10),(14,5),(6,7),(8,6),(4,8),(11,6),(5,9),(7,5),(13,7),(4,6),(9,8)])
P['6-sabado-story-pase'] = ('story', fx(1080,1920,451,540,1000,70) + f"""
<div class="abs" style="left:56px;top:96px"><span class="tag">Lexa · asistente legal</span></div>
<h1 class="abs" style="left:52px;top:180px;font-size:128px;letter-spacing:-5px;line-height:.95">Tu boleto<br><span class="or">para entrar.</span></h1>
<div style="position:absolute;z-index:5;left:130px;top:560px;width:820px;height:1060px;transform:rotate(-3deg);filter:drop-shadow(0 50px 60px rgba(0,0,0,.6))">
 <div style="width:820px;height:1060px;border-radius:40px;background:linear-gradient(160deg,#FBD27A,#F2B544 40%,#E08A2E);color:#0F2144;position:relative;-webkit-mask:radial-gradient(circle 46px at 0 700px,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 46px at 100% 700px,transparent 98%,#000) right/51% 100% no-repeat;mask:radial-gradient(circle 46px at 0 700px,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 46px at 100% 700px,transparent 98%,#000) right/51% 100% no-repeat">
  <div style="position:absolute;inset:24px;border:4px dashed rgba(15,33,68,.45);border-radius:28px"></div>
  <img src="logo-star-icon.png" style="position:absolute;left:60px;top:60px;width:120px;filter:brightness(.2)">
  <div style="position:absolute;left:210px;top:78px;font-weight:800;font-size:40px;letter-spacing:8px">PASE FUNDADOR</div>
  <div style="position:absolute;left:60px;top:230px;font-weight:800;font-size:200px;letter-spacing:-10px;line-height:.85">7 DÍAS<br>GRATIS</div>
  <div style="position:absolute;left:60px;top:610px;font-weight:700;font-size:48px">Solo <b style="font-weight:800">5 cupos</b></div>
  <div style="position:absolute;left:40px;right:40px;top:700px;border-top:6px dashed rgba(15,33,68,.55)"></div>
  <div style="position:absolute;left:60px;top:760px;display:flex">{tkt_bars}</div>
  <div style="position:absolute;left:60px;top:895px;font-weight:800;font-size:46px;line-height:1.1">Escribe LEXA<br>0961228420</div>
 </div>
</div>
<img class="edu" src="edu-cut.webp" style="right:-60px;bottom:150px;height:640px;z-index:8">
""" + band(0))

# 7 DOM post (Edu Star personal) cuaderno con espiral
holes = ''.join(f'<div style="position:absolute;left:-26px;top:{70+i*88}px;width:76px;height:24px;border-radius:12px;background:linear-gradient(180deg,#c9c9c9,#6b6b6b);box-shadow:0 4px 6px rgba(0,0,0,.4)"></div><div style="position:absolute;left:28px;top:{76+i*88}px;width:14px;height:14px;border-radius:50%;background:#0F2144"></div>' for i in range(9))
lines = ''.join(f'<div style="position:absolute;left:90px;right:30px;top:{250+i*86}px;border-top:3px solid rgba(21,44,87,.18)"></div>' for i in range(9))
def q(n, t, top):
    return f'<div style="position:absolute;left:90px;top:{top}px;font-weight:800;font-size:50px;color:#0F2144;letter-spacing:-1px"><span style="color:#E08A2E">{n}.</span> {t}</div>'
P['7-domingo-cuaderno'] = ('post', fx(1080,1350,461,540,640,50) + f"""
<div class="abs" style="left:56px;top:70px"><span class="tag">Edu Star</span></div>
<h1 class="abs" style="left:52px;top:150px;font-size:100px;letter-spacing:-4px;line-height:.98;width:760px">3 preguntas<br><span class="or">para cerrar<br>2026.</span></h1>
<div style="position:absolute;z-index:5;left:60px;top:500px;width:560px;height:830px;border-radius:14px;background:linear-gradient(180deg,#F8F4EA,#EDE6D3);transform:rotate(-3deg);box-shadow:0 36px 70px rgba(0,0,0,.55)">
 {holes}{lines}
 <div style="position:absolute;left:90px;top:50px;font-weight:700;font-size:28px;letter-spacing:5px;color:rgba(15,33,68,.55)">DOM · 27 DIC</div>
 {q(1,'¿Qué funcionó?',212)}
 {q(2,'¿Qué suelto?',212+172)}
 {q(3,'¿Qué sigue?',212+344)}
 <div style="position:absolute;left:90px;top:640px;width:380px;border-top:5px solid #E08A2E"></div>
</div>
<img class="edu" src="edu-cut.webp" style="right:-60px;bottom:150px;height:930px;z-index:7">
<div style="position:absolute;z-index:9;left:56px;top:1260px;display:none"></div>
""" + band())

async def main():
    out = os.path.join(BASE, 'out10'); os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name,(kind,inner) in P.items():
            h = 1350 if kind=='post' else 1920
            path = os.path.join(BASE, f'{name}.html'); open(path,'w').write(page(inner,kind))
            pg = await b.new_page(viewport={'width':1080,'height':h}); await pg.goto('file://'+path)
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(out,f'{name}.png')); await pg.close()
            os.remove(path)
        await b.close()
asyncio.run(main())
