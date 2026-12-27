import asyncio, os, math, random
from playwright.async_api import async_playwright
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read().split("pieces = {}")[0]
exec(src)

# Semana 11 (28 dic - 3 ene): resaltador sobre hoja, tablero de evidencias con hilo, indicador "escribiendo..." gigante,
# hoja de calendario con esquina doblada, fuegos artificiales SVG, rejilla de 12 meses, perilla de volumen
P = {}

# 1 LUN (Hipotesis A: PROMESA DE ANO) hoja de propositos con resaltador
def ln(t, top, hl=False):
    inner = f'<span style="position:relative;display:inline-block"><span style="position:absolute;left:-14px;right:-14px;top:10px;bottom:2px;background:linear-gradient(100deg,rgba(242,181,68,.95),rgba(224,138,46,.9));transform:rotate(-1.2deg);border-radius:6px 18px 8px 16px;z-index:0"></span><span style="position:relative;z-index:1">{t}</span></span>' if hl else t
    return f'<div style="position:absolute;left:70px;top:{top}px;font-weight:{800 if hl else 600};font-size:{50 if hl else 42}px;color:#0F2144;letter-spacing:-1px;opacity:{1 if hl else .55}">{inner}</div>'
rules = ''.join(f'<div style="position:absolute;left:40px;right:40px;top:{210+i*96}px;border-top:3px solid rgba(21,44,87,.16)"></div>' for i in range(7))
P['1-lunes-resaltador'] = ('post', fx(1080,1350,501,700,640,60) + f"""
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · asistente legal</span></div>
<h1 class="abs" style="left:52px;top:140px;font-size:112px;letter-spacing:-5px;line-height:.92">Propósito<br><span class="or">2027.</span></h1>
<div style="position:absolute;z-index:5;left:56px;top:520px;width:640px;height:620px;border-radius:10px;background:linear-gradient(180deg,#F8F4EA,#EDE6D3);transform:rotate(-3deg);box-shadow:0 36px 70px rgba(0,0,0,.55)">
 {rules}
 <div style="position:absolute;left:70px;top:56px;font-weight:700;font-size:26px;letter-spacing:5px;color:rgba(15,33,68,.55)">MIS PROPÓSITOS</div>
 {ln('Ordenar mi agenda',230)}{ln('Delegar lo repetitivo',326)}{ln('Citar el artículo',422,True)}{ln('Cerrar a tiempo',518)}
</div>
<img class="edu" src="edu-cut.webp" style="right:-70px;bottom:150px;height:900px;z-index:7">
<div style="position:absolute;z-index:9;right:56px;top:150px"><span class="btn" style="font-size:32px;display:block;line-height:1.2;padding:16px 28px">Escribe <b>LEXA</b><br>al 0961228420</span></div>
""" + band())

# 2 MAR (Hipotesis B: DEMOSTRACION del proceso) tablero de evidencias con hilo
dots = ''.join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="rgba(245,241,232,.14)"/>' for x in range(30,1080,48) for y in range(30,1200,48))
def card(x,y,rot,n,t,w=300):
    return f'''<div style="position:absolute;z-index:6;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);background:linear-gradient(180deg,#F8F4EA,#EDE6D3);color:#0F2144;border-radius:10px;padding:46px 26px 28px;box-shadow:0 28px 50px rgba(0,0,0,.5)">
    <div style="position:absolute;left:{w//2-17}px;top:-14px;width:34px;height:34px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#FBD27A,#C9731A);box-shadow:0 8px 12px rgba(0,0,0,.5)"></div>
    <div style="font-weight:800;font-size:92px;line-height:.8;color:#E08A2E">{n}</div><div style="font-weight:800;font-size:44px;letter-spacing:-1px;margin-top:10px">{t}</div></div>'''
P['2-martes-tablero'] = ('post', f"""
<svg class="abs" style="left:0;top:0;z-index:1" width="1080" height="1350">{dots}</svg><div class="vig"></div>
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · asistente legal</span></div>
<h1 class="abs" style="left:52px;top:140px;font-size:120px;letter-spacing:-5px;line-height:.92">Conecta<br><span class="or">el caso.</span></h1>
<svg class="abs" style="left:0;top:0;z-index:7;pointer-events:none" width="1080" height="1350" fill="none" stroke="#E08A2E" stroke-width="5" stroke-linecap="round" style="filter:drop-shadow(0 4px 6px rgba(0,0,0,.5))"><path d="M200 524 C300 450 460 500 535 642"/><path d="M535 642 C610 500 790 470 845 542"/></svg>
{card(60,520,-5,'1','Pregunta')}{card(380,640,3,'2','Artículo')}{card(700,540,-3,'3','Respuesta')}
<img class="edu" src="edu-cut.webp" style="right:-30px;bottom:150px;height:480px;z-index:8">
<div style="position:absolute;z-index:9;left:56px;top:1010px"><span class="btn" style="font-size:34px;display:block;line-height:1.2;padding:16px 30px">Escribe <b>LEXA</b><br>al 0961228420</span></div>
""" + band())

# 3 MIE story (Star Studio, bots) indicador "escribiendo..." gigante
P['3-miercoles-story-escribiendo'] = ('story', fx(1080,1920,521,540,1000,70) + """
<div class="abs" style="left:56px;top:96px"><span class="tag">Star Studio · bots de WhatsApp</span></div>
<h1 class="abs" style="left:52px;top:180px;font-size:140px;letter-spacing:-6px;line-height:.93">Tu bot<br>escribe.<br><span class="or">Tú descansas.</span></h1>
<div style="position:absolute;z-index:3;left:60px;top:760px;width:900px;height:420px;border-radius:50%;background:radial-gradient(circle,rgba(224,138,46,.5),transparent 70%);filter:blur(40px)"></div>
<div style="position:absolute;z-index:6;left:70px;top:780px;width:760px;height:300px;border-radius:150px 150px 150px 40px;background:var(--cream);box-shadow:0 40px 70px rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center;gap:48px">
 <div style="width:78px;height:78px;border-radius:50%;background:#0F2144;opacity:.35"></div>
 <div style="width:96px;height:96px;border-radius:50%;background:#E08A2E;box-shadow:0 0 30px rgba(224,138,46,.7)"></div>
 <div style="width:78px;height:78px;border-radius:50%;background:#0F2144;opacity:.35"></div>
</div>
<div style="position:absolute;z-index:6;left:84px;top:1110px;font-weight:700;font-size:36px;letter-spacing:3px;color:var(--gold)">ESCRIBIENDO…</div>
<img class="edu" src="edu-cut.webp" style="right:-60px;top:900px;height:820px;z-index:5">
<div style="position:absolute;z-index:9;left:56px;top:1455px"><span class="btn" style="font-size:34px;display:block;padding:14px 30px">Escríbeme al 0961228420</span></div>
""" + band(210))

# 4 JUE post (Star Studio, 31 dic) hoja de calendario con esquina doblada
P['4-jueves-calendario'] = ('post', fx(1080,1350,541,700,700,50) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Star Studio · bots de WhatsApp</span></div>
<h1 class="abs" style="left:52px;top:140px;font-size:104px;letter-spacing:-4px;line-height:.93;width:560px">Último día<br><span class="or">del año.</span></h1>
<div style="position:absolute;z-index:5;left:60px;top:470px;width:600px;height:680px;transform:rotate(-4deg);filter:drop-shadow(0 40px 60px rgba(0,0,0,.6))">
 <div style="position:relative;width:600px;height:680px;border-radius:14px;overflow:hidden;background:#F8F4EA;color:#0F2144">
  <div style="height:150px;background:linear-gradient(180deg,#F2B544,#E08A2E);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:54px;letter-spacing:8px">DICIEMBRE</div>
  <div style="text-align:center;font-weight:800;font-size:330px;letter-spacing:-16px;line-height:1;margin-top:20px">31</div>
  <div style="padding-left:50px;font-weight:700;font-size:34px;letter-spacing:6px;color:rgba(15,33,68,.55)">JUEVES · 2026</div>
  <div style="position:absolute;right:0;bottom:0;width:100px;height:100px;background:linear-gradient(315deg,#0F2144 0 50%,#d9d1bb 50% 100%);box-shadow:-10px -10px 20px rgba(0,0,0,.25)"></div>
 </div>
</div>
<img class="edu" src="edu-cut.webp" style="right:-70px;bottom:150px;height:930px;z-index:7">
""" + band())

# 5 VIE post (Edu Star + Star Studio, 1 ene) fuegos artificiales
def burst(cx, cy, r, col, n=22, seed=1):
    rnd = random.Random(seed); o = []
    for i in range(n):
        a = i * 2*math.pi/n + rnd.uniform(-.06,.06); rr = r*rnd.uniform(.82,1.08)
        x1, y1 = cx+rr*.32*math.cos(a), cy+rr*.32*math.sin(a); x2, y2 = cx+rr*math.cos(a), cy+rr*math.sin(a)
        o.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="url(#fw{col[1:]})" stroke-width="7" stroke-linecap="round"/>')
        o.append(f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="9" fill="{col}"/><circle cx="{cx+rr*1.12*math.cos(a):.0f}" cy="{cy+rr*1.12*math.sin(a):.0f}" r="4" fill="{col}" opacity=".6"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="#fff" opacity=".9"/>')
    return ''.join(o)
defs = ''.join(f'<linearGradient id="fw{c}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#{c}" stop-opacity="0"/><stop offset="1" stop-color="#{c}"/></linearGradient>' for c in ['F2B544','E08A2E','F5F1E8'])
fw = burst(250,330,230,'#F2B544',24,1)+burst(830,250,190,'#E08A2E',20,2)+burst(900,620,150,'#F5F1E8',18,3)+burst(120,700,120,'#E08A2E',16,4)
P['5-viernes-ano-nuevo'] = ('post', f"""
<svg class="abs" style="left:0;top:0;z-index:2" width="1080" height="1350"><defs>{defs}<filter id="gb" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9"/></filter></defs>
<g filter="url(#gb)" opacity=".8">{fw}</g>{fw}</svg><div class="vig"></div>
<div class="abs" style="left:56px;top:70px"><span class="tag">1 de enero · Edu Star</span></div>
<div class="abs" style="left:40px;top:540px;z-index:6;font-weight:800;font-size:330px;letter-spacing:-18px;line-height:.85;background:linear-gradient(180deg,#F7C25E,#E08A2E 70%,#B86A18);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 50px rgba(224,138,46,.5))">2027</div>
<h1 class="abs" style="left:52px;top:840px;font-size:104px;letter-spacing:-4px;line-height:.95">Feliz año<br><span class="or">nuevo.</span></h1>
<img class="edu" src="edu-cut.webp" style="right:-70px;bottom:150px;height:850px;z-index:7">
""" + band())

# 6 SAB story (Edu Star personal) rejilla de 12 meses
meses = ['ENE','FEB','MAR','ABR','MAY','JUN','JUL','AGO','SEP','OCT','NOV','DIC']
cells = ''.join((f'<div style="height:140px;border-radius:26px;background:linear-gradient(160deg,#F7C25E,#E08A2E);color:#0F2144;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:64px;box-shadow:0 0 60px rgba(224,138,46,.7),0 20px 40px rgba(0,0,0,.4);transform:scale(1.06)">{m}</div>' if i==0 else f'<div style="height:140px;border-radius:26px;border:3px solid rgba(245,241,232,.28);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:56px;color:rgba(245,241,232,.4)">{m}</div>') for i,m in enumerate(meses))
P['6-sabado-story-meses'] = ('story', fx(1080,1920,561,540,800,60) + f"""
<div class="abs" style="left:56px;top:96px"><span class="tag">Edu Star · 2027</span></div>
<h1 class="abs" style="left:52px;top:180px;font-size:136px;letter-spacing:-6px;line-height:.93">Enero es<br>solo el <span class="or">primero.</span></h1>
<div style="position:absolute;z-index:5;left:56px;top:540px;width:968px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px">{cells}</div>
<img class="edu" src="edu-cut.webp" style="right:-20px;bottom:210px;height:520px;z-index:7">
""" + band(210))

# 7 DOM post (Edu Star personal) perilla de volumen
ticks = ''.join(f'<line x1="540" y1="{800-300}" x2="540" y2="{800-330}" stroke="{"#F2B544" if i<=17 else "rgba(245,241,232,.3)"}" stroke-width="{8 if i%3==0 else 4}" stroke-linecap="round" transform="rotate({-135+i*15} 540 800)"/>' for i in range(19))
P['7-domingo-perilla'] = ('post', fx(1080,1350,571,540,800,50) + f"""
<div class="abs" style="left:56px;top:70px"><span class="tag">Edu Star</span></div>
<h1 class="abs" style="left:52px;top:140px;font-size:104px;letter-spacing:-4px;line-height:.95">Sube el volumen<br><span class="or">a tu 2027.</span></h1>
<svg class="abs" style="left:0;top:0;z-index:4" width="1080" height="1350"><defs><filter id="kb" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter></defs>
<path d="M{540+300*math.cos(math.radians(135))} {800+300*math.sin(math.radians(135))} A300 300 0 1 1 {540+300*math.cos(math.radians(45))} {800+300*math.sin(math.radians(45))}" fill="none" stroke="#E08A2E" stroke-width="20" opacity=".5" filter="url(#kb)"/>{ticks}</svg>
<div style="position:absolute;z-index:5;left:340px;top:600px;width:400px;height:400px;border-radius:50%;background:conic-gradient(from 20deg,#35599f,#1b3566,#4a76c8,#152C57,#35599f);box-shadow:0 40px 70px rgba(0,0,0,.6),inset 0 0 0 10px #0F2144,inset 0 0 0 14px rgba(255,255,255,.12)">
 <div style="position:absolute;left:186px;top:34px;width:28px;height:120px;border-radius:14px;background:#E08A2E;box-shadow:0 0 24px rgba(224,138,46,.9);transform-origin:14px 166px;transform:rotate(120deg)"></div>
</div>
<img class="edu" src="edu-cut.webp" style="left:-80px;bottom:150px;height:760px;z-index:8">
""" + band())

async def main():
    out = os.path.join(BASE, 'out11'); os.makedirs(out, exist_ok=True)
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
