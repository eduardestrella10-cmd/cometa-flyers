import asyncio, os, math, random
from playwright.async_api import async_playwright
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read().split("pieces = {}")[0]
exec(src)

# Semana 8 (23-29 nov 2026): lupa que revela el articulo, sticker die-cut, pantalla de bloqueo con notificaciones,
# noticiero con cinta en bucle, bateria de 5 cupos, foco de escenario, barra de carga
CSS8 = CSS + """
.ticker{white-space:nowrap;font-weight:800;letter-spacing:2px}
"""
def page8(inner, kind):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS8}</style></head><body><div class='c {kind}'>{inner}</div></body></html>"
P = {}

# 1 LUN (Hipotesis A: gancho PREGUNTA) lupa sobre documento borroso
def lines(hl=False):
    out=''
    ws=[760,820,700,800,640,780,720,820,600]
    for i,w in enumerate(ws):
        y=40+i*54
        if i==4 and hl:
            out+=f'<div style="position:absolute;left:36px;top:{y-14}px;width:{w}px;height:48px;border-radius:10px;background:#E08A2E;color:#0F2144;font-weight:800;font-size:34px;line-height:48px;padding-left:16px;letter-spacing:2px">ARTÍCULO</div>'
        else:
            out+=f'<div style="position:absolute;left:36px;top:{y}px;width:{w}px;height:20px;border-radius:10px;background:#0F2144;opacity:.55"></div>'
    return out
sheet = lambda hl, extra='': f'<div style="position:absolute;left:0;top:0;width:900px;height:560px;background:var(--cream);border-radius:20px;{extra}">{lines(hl)}</div>'
P['1-lunes-donde-dice'] = ('post', fx(1080,1350,181,540,700,40) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · asistente legal</span></div>
<h1 class="abs" style="left:52px;top:150px;font-size:150px;letter-spacing:-6px;line-height:.95">¿Dónde<br>dice <span class="or">eso?</span></h1>
<div style="position:absolute;z-index:5;left:90px;top:430px;width:900px;height:560px;transform:rotate(-3deg);box-shadow:0 40px 80px rgba(0,0,0,.55)">
 <div style="filter:blur(5px)">""" + sheet(False) + """</div>
 <div style="position:absolute;inset:0;clip-path:circle(190px at 560px 290px)">""" + sheet(True) + """</div>
 <div style="position:absolute;left:370px;top:100px;width:380px;height:380px;border-radius:50%;border:26px solid #E08A2E;box-shadow:0 0 60px rgba(224,138,46,.8),inset 0 0 40px rgba(255,255,255,.25);background:radial-gradient(circle at 30% 25%,rgba(255,255,255,.28),transparent 45%)"></div>
 <div style="position:absolute;left:700px;top:430px;width:200px;height:48px;border-radius:24px;background:#E08A2E;transform:rotate(48deg);transform-origin:0 50%;box-shadow:0 0 30px rgba(224,138,46,.6)"></div>
</div>
<div class="abs" style="left:56px;top:1020px;font-size:42px;font-weight:700;line-height:1.15;z-index:9">Lexa lo encuentra <span class="or">y cita el artículo.</span></div><div style="position:absolute;z-index:9;left:56px;top:1100px"><span class="btn" style="font-size:34px;display:block;padding:14px 32px">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band(0) + """
""")
P['1-lunes-donde-dice'] = (P['1-lunes-donde-dice'][0], P['1-lunes-donde-dice'][1].replace('Lexa lo encuentra <span class="or">y cita el artículo.</span></div>','Lexa lo encuentra <span class="or">y cita el artículo.</span></div><div class="abs" style="left:56px;top:1170px;z-index:9;display:none"></div>'))

# 2 MAR (Hipotesis B: gancho AFIRMACION/orden) sticker die-cut de Edu
outline = ''.join(f'drop-shadow({round(9*math.cos(math.radians(a)),1)}px {round(9*math.sin(math.radians(a)),1)}px 0 #F5F1E8) ' for a in range(0,360,45))
P['2-martes-sticker'] = ('post', fx(1080,1350,191,700,650,40) + f"""
<div class="abs" style="left:56px;top:70px"><span class="tag">Para abogados</span></div>
<h1 class="abs" style="left:52px;top:150px;font-size:150px;letter-spacing:-6px;line-height:.92">Cita.<br><span class="or">No inventes.</span></h1>
<img src="edu-cut.webp" style="position:absolute;z-index:6;right:20px;bottom:170px;height:700px;transform:rotate(-5deg);filter:{outline} drop-shadow(0 30px 40px rgba(0,0,0,.55))">
<div style="position:absolute;z-index:8;left:70px;top:760px;transform:rotate(-7deg);background:var(--cream);color:#0F2144;font-weight:800;font-size:50px;padding:20px 34px;border-radius:26px;box-shadow:0 18px 40px rgba(0,0,0,.45);line-height:1.1">Cada respuesta<br>con su <span style="color:#E08A2E">artículo</span></div>
<div style="position:absolute;z-index:8;left:90px;top:1000px;transform:rotate(3deg)"><span class="btn" style="font-size:34px;display:block;line-height:1.2">Escribe <b>LEXA</b><br>al 0961228420</span></div>
""" + band())

# 3 MIE story (Star Studio, bots) pantalla de bloqueo con notificaciones
def notif(top, who, msg, mine=False):
    bg = '#0F2144' if mine else 'rgba(245,241,232,.96)'
    col = '#F5F1E8' if mine else '#0F2144'
    bd = 'border:3px solid rgba(224,138,46,.7);' if mine else ''
    return f"""<div style="position:absolute;left:40px;right:40px;top:{top}px;border-radius:34px;padding:26px 32px;background:{bg};color:{col};{bd}box-shadow:0 20px 50px rgba(0,0,0,.45)">
 <div style="font-size:26px;font-weight:700;letter-spacing:1px;color:#E08A2E">{who}</div><div style="font-size:38px;font-weight:600;line-height:1.2;margin-top:6px">{msg}</div></div>"""
P['3-miercoles-story-bloqueo'] = ('story', fx(1080,1920,201,540,900,50) + """
<div class="abs" style="left:56px;top:96px"><span class="tag">Star Studio · bots de WhatsApp</span></div>
<h1 class="abs" style="left:52px;top:180px;font-size:150px;letter-spacing:-6px;line-height:.95">Tu bot<br><span class="or">responde.</span></h1>
<div style="position:absolute;z-index:5;left:70px;top:560px;width:760px;height:1000px;border-radius:90px;border:10px solid #2a4b88;background:linear-gradient(180deg,#1b3566,#0F2144);box-shadow:0 50px 100px rgba(0,0,0,.6),0 0 90px rgba(224,138,46,.35);transform:rotate(3deg)">
 <div style="text-align:center;font-weight:800;font-size:170px;letter-spacing:-6px;margin-top:60px;line-height:1">11:48</div>
 <div style="text-align:center;font-weight:600;font-size:32px;color:#F2B544;letter-spacing:3px">DOMINGO</div>
""" + notif(330,'WHATSAPP · AHORA','Hola, ¿tienen disponible esta semana?') + notif(560,'TU BOT ✓✓','¡Hola! Claro, te cuento ahora mismo.',True) + notif(790,'WHATSAPP · AHORA','Perfecto, ¿cómo reservo?') + """
</div>
<img class="edu" src="edu-cut.webp" style="right:-60px;bottom:210px;height:520px;z-index:7">
<div class="abs" style="left:56px;top:1600px;z-index:9;font-size:42px;font-weight:700;line-height:1.15">Aunque tú ya <span class="or">descansas.</span></div><div style="position:absolute;z-index:9;left:56px;top:1700px"><span class="btn" style="font-size:30px;display:block;padding:12px 30px">Escríbeme al 0961228420</span></div>
<div class="abs" style="left:56px;top:1720px;z-index:9"><span class="btn" style="font-size:30px;display:none">x</span></div>
""" + band(0))

# 4 JUE post (Star Studio) noticiero: ultima hora + cinta en bucle
tick = ('BOTS DE WHATSAPP  ·  STAR STUDIO  ·  ESCRÍBEME 0961228420  ·  ' * 4)
P['4-jueves-noticiero'] = ('post', fx(1080,1350,211,540,500,40) + f"""
<div style="position:absolute;z-index:1;left:0;right:0;top:0;height:720px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.05) 0 2px,transparent 2px 90px)"></div>
<div class="abs" style="left:56px;top:70px"><span class="tag">Star Studio</span></div>
<img class="edu" src="edu-cut.webp" style="right:-20px;bottom:150px;height:1040px;z-index:4">
<div style="position:absolute;z-index:8;left:0;top:700px;width:860px;display:flex;flex-direction:column">
 <div style="background:var(--or);color:#0F2144;font-weight:800;font-size:40px;letter-spacing:4px;padding:14px 56px;width:560px;white-space:nowrap">ÚLTIMA HORA</div>
 <div style="background:var(--cream);color:#0F2144;font-weight:800;font-size:84px;letter-spacing:-3px;line-height:1;padding:30px 56px 34px">Tu negocio<br><span style="color:#E08A2E">ya responde solo.</span></div>
</div>
<div style="position:absolute;z-index:9;left:0;right:0;top:1130px;height:70px;background:#0F2144;border-top:4px solid var(--or);border-bottom:4px solid var(--or);overflow:hidden"><div class="ticker" style="font-size:34px;line-height:62px;color:var(--cream);margin-left:-120px">{tick}</div></div>
""" + band())

# 5 VIE post (Lexa, vigencia pendiente) bateria de 5 cupos
cells = ''.join(f'<div style="position:absolute;left:{30+i*168}px;top:30px;width:150px;height:200px;border-radius:22px;background:linear-gradient(180deg,#F2B544,#E08A2E);box-shadow:0 0 40px rgba(224,138,46,.8)"><div style="text-align:center;line-height:200px;font-weight:800;font-size:90px;color:#0F2144">{i+1}</div></div>' for i in range(5))
P['5-viernes-bateria'] = ('post', wm(-100,700,720) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · pase fundador</span></div>
<div style="position:absolute;z-index:5;left:70px;top:210px;width:900px;height:260px;border-radius:50px;border:14px solid var(--cream);box-shadow:0 0 80px rgba(224,138,46,.55)">""" + cells + """</div>
<div style="position:absolute;z-index:5;left:970px;top:290px;width:44px;height:100px;border-radius:0 22px 22px 0;background:var(--cream)"></div>
<h1 class="abs" style="left:56px;top:540px;width:968px;text-align:center;font-size:190px;letter-spacing:-8px;line-height:.9">7 DÍAS<br><span class="or">GRATIS</span></h1>
<div class="abs" style="left:56px;top:960px;width:968px;text-align:center;font-size:44px;font-weight:700">Solo <span class="gold">5 cupos</span> fundadores</div>
<div class="abs" style="left:56px;top:1050px;width:968px;text-align:center"><span class="btn" style="font-size:36px;display:inline-block">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band())

# 6 SAB story (Edu Star personal) foco de escenario
rnd = random.Random(7)
dust = ''.join(f'<div style="position:absolute;z-index:6;left:{rnd.randint(250,830)}px;top:{rnd.randint(300,1300)}px;width:{s}px;height:{s}px;border-radius:50%;background:rgba(255,236,190,.8);filter:blur(1px)"></div>' for s in [rnd.randint(4,10) for _ in range(40)])
P['6-sabado-story-foco'] = ('story', """
<div style="position:absolute;inset:0;z-index:0;background:#080f22"></div>
<div style="position:absolute;z-index:1;left:0;top:0;width:1080px;height:1500px;background:linear-gradient(180deg,rgba(255,236,190,.55),rgba(255,236,190,.10) 80%,transparent);clip-path:polygon(380px 0,700px 0,1010px 1480px,70px 1480px)"></div>
<div style="position:absolute;z-index:2;left:80px;top:1330px;width:920px;height:200px;border-radius:50%;background:radial-gradient(ellipse,rgba(224,138,46,.7),transparent 70%)"></div>
<div class="abs" style="left:56px;top:96px"><span class="tag">Edu Star</span></div>
<h1 class="abs" style="left:52px;top:180px;font-size:200px;letter-spacing:-8px;line-height:.9">Hazte<br><span class="or">ver.</span></h1>
<img class="edu" src="edu-cut.webp" style="left:230px;bottom:420px;height:1000px;z-index:5">
""" + dust + """
<div class="abs" style="left:56px;top:1600px;z-index:9;font-size:42px;font-weight:700;line-height:1.15">Nadie aplaude<br><span class="or">lo que no muestras.</span></div>
<div style="position:absolute;z-index:9;left:560px;top:1640px"><span class="btn" style="font-size:30px;display:block;padding:12px 30px">Sígueme @eduustaar</span></div>
""" + band(0))

# 7 DOM post (Edu Star personal) barra de carga
P['7-domingo-carga'] = ('post', fx(1080,1350,221,540,640,40) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Edu Star</span></div>
<h1 class="abs" style="left:52px;top:150px;font-size:170px;letter-spacing:-7px;line-height:.9">Tu lunes<br><span class="or">cargando…</span></h1>
<div style="position:absolute;z-index:5;left:56px;top:760px;width:968px;height:90px;border-radius:45px;background:rgba(245,241,232,.14);border:4px solid rgba(245,241,232,.5)">
 <div style="position:absolute;left:0;top:0;height:100%;width:70%;border-radius:45px;background:linear-gradient(90deg,#E08A2E,#F2B544);box-shadow:0 0 50px rgba(224,138,46,.9)"></div></div>
<img class="edu" src="edu-cut.webp" style="left:520px;bottom:560px;height:430px;z-index:7;display:none">
<div class="abs" style="left:56px;top:900px;font-size:48px;font-weight:700;line-height:1.15">Empieza hoy lo que<br><span class="or">quieres ver el lunes.</span></div>
<img class="edu" src="edu-cut.webp" style="right:-30px;bottom:150px;height:560px;z-index:7">
<div class="abs" style="left:56px;top:1090px"><span class="btn" style="font-size:32px;display:block">Guárdalo para el lunes</span></div>
""" + band())

async def main():
    out = os.path.join(BASE, 'out8'); os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name,(kind,inner) in P.items():
            h = 1350 if kind=='post' else 1920
            path = os.path.join(BASE, f'{name}.html'); open(path,'w').write(page8(inner,kind))
            pg = await b.new_page(viewport={'width':1080,'height':h}); await pg.goto('file://'+path)
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(out,f'{name}.png')); await pg.close()
            os.remove(path)
        await b.close()
asyncio.run(main())
