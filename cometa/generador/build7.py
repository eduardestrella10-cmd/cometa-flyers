import asyncio, os
from playwright.async_api import async_playwright
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read().split("pieces = {}")[0]
exec(src)

# Semana 7 (16-22 nov 2026): campo de texto gigante con cursor, halftone naranja, doble check gigante,
# interruptor ON, medidor de cupos en arco, collage de fotos con cinta, notas adhesivas
CSS7 = CSS + """
.outl{-webkit-text-stroke:4px rgba(245,241,232,.6);color:transparent}
@keyframes x{}
"""
def page7(inner, kind):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS7}</style></head><body><div class='c {kind}'>{inner}</div></body></html>"
P = {}

# 1 LUN (Hipotesis A: SIN foto, solo interfaz) campo de texto gigante con cursor
P['1-lunes-escribe'] = ('post', fx(1080,1350,71,540,600,45) + """
<div class="glow" style="width:1000px;height:520px;left:40px;top:380px"></div>
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · asistente legal</span></div>
<h1 class="abs" style="left:48px;top:140px;font-size:270px;letter-spacing:-10px">Escribe.</h1>
<div style="position:absolute;z-index:7;left:56px;top:470px;width:968px;height:300px;border-radius:70px;background:var(--cream);box-shadow:0 40px 90px rgba(0,0,0,.55),0 0 80px rgba(224,138,46,.55)">
 <div style="position:absolute;left:60px;top:70px;font-size:70px;font-weight:700;color:#0F2144;line-height:1.1;width:700px">¿Qué dice el<br>artículo…</div>
 <div style="position:absolute;left:520px;top:150px;width:12px;height:90px;border-radius:6px;background:#E08A2E"></div>
 <div style="position:absolute;right:36px;top:75px;width:150px;height:150px;border-radius:50%;background:linear-gradient(135deg,#F2B544,#E08A2E);display:flex;align-items:center;justify-content:center;box-shadow:0 0 40px rgba(224,138,46,.8)">
  <svg width="80" height="80" viewBox="0 0 24 24" fill="none" stroke="#0F2144" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M5 12l7-7 7 7"/></svg></div>
</div>
<div class="abs" style="left:56px;top:850px;font-size:54px;font-weight:700;line-height:1.15">Lexa responde<br><span class="or">y cita el artículo.</span></div>
<div class="abs" style="left:56px;top:1040px"><span class="btn" style="font-size:36px;display:block">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band())

# 2 MAR (Hipotesis B: Edu protagonista) halftone naranja
P['2-martes-halftone'] = ('post', """
<div style="position:absolute;inset:0;z-index:1;background:radial-gradient(circle,#E08A2E 5px,transparent 6px) 0 0/26px 26px;
 -webkit-mask-image:radial-gradient(ellipse 620px 760px at 72% 55%,#000 0%,transparent 75%);mask-image:radial-gradient(ellipse 620px 760px at 72% 55%,#000 0%,transparent 75%)"></div>
<div class="glow" style="width:760px;height:760px;right:-120px;top:300px"></div>
<div class="abs" style="left:56px;top:70px"><span class="tag">Para abogados</span></div>
<h1 class="abs" style="left:52px;top:160px;font-size:132px;letter-spacing:-5px;line-height:.95">Tú<br>decides.</h1>
<h1 class="abs or" style="left:52px;top:560px;font-size:132px;letter-spacing:-5px;line-height:.95">Lexa<br>busca.</h1>
<img class="edu" src="edu-cut.webp" style="right:-40px;bottom:150px;height:1010px;z-index:6">
<div class="abs" style="left:56px;top:930px;font-size:34px;font-weight:600;line-height:1.2;width:420px">Cada respuesta cita su artículo.</div>
<div class="abs" style="left:56px;top:1020px"><span class="btn" style="font-size:30px;display:block;line-height:1.2">Escribe <b>LEXA</b><br>al 0961228420</span></div>
""" + band())

# 3 MIE story (Star Studio, bots) doble check gigante
chk = lambda dx, op: f'<path d="M{70+dx} 330 L{210+dx} 470 L{470+dx} 160" fill="none" stroke="#E08A2E" stroke-opacity="{op}" stroke-width="64" stroke-linecap="round" stroke-linejoin="round"/>'
P['3-miercoles-story-doble-check'] = ('story', fx(1080,1920,73,540,800,50) + """
<div class="abs" style="left:56px;top:100px"><span class="tag">Star Studio · bots de WhatsApp</span></div>
<h1 class="abs" style="left:56px;top:210px;font-size:150px;letter-spacing:-6px;line-height:.95">Visto.<br><span class="or">Respondido.</span></h1>
<svg style="position:absolute;z-index:4;left:60px;top:700px;filter:drop-shadow(0 0 40px rgba(224,138,46,.85))" width="760" height="620" viewBox="0 0 760 620">""" + chk(0,.55) + chk(150,1) + """</svg>
<img class="edu" src="edu-cut.webp" style="right:-40px;bottom:210px;height:880px;z-index:5">
<div class="abs" style="left:56px;top:1380px;font-size:48px;font-weight:700;line-height:1.15;width:560px;z-index:9">Tu bot contesta<br><span class="or">aunque duermas.</span></div>
<div class="abs" style="left:56px;top:1520px;z-index:9"><span class="btn" style="font-size:30px;display:block">Escríbeme al 0961228420</span></div>
""" + band(0))

# 4 JUE post (Star Studio) interruptor ON
P['4-jueves-interruptor'] = ('post', fx(1080,1350,83,540,700,40) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Star Studio</span></div>
<h1 class="abs" style="left:52px;top:150px;font-size:104px;letter-spacing:-4px;line-height:.98">Atención<br>al cliente</h1>
<div class="glow" style="width:900px;height:460px;left:80px;top:470px"></div>
<div style="position:absolute;z-index:6;left:140px;top:500px;width:800px;height:340px;border-radius:170px;background:linear-gradient(90deg,#E08A2E,#F2B544);box-shadow:0 0 90px rgba(224,138,46,.85),inset 0 8px 24px rgba(0,0,0,.25)">
 <div style="position:absolute;left:70px;top:90px;font-size:140px;font-weight:800;color:#0F2144;letter-spacing:-4px;line-height:1.1">ON</div>
 <div style="position:absolute;right:20px;top:20px;width:300px;height:300px;border-radius:50%;background:var(--cream);box-shadow:0 20px 50px rgba(0,0,0,.45)"></div>
</div>
<img class="edu" src="edu-cut.webp" style="left:-50px;bottom:150px;height:520px;z-index:7">
<div class="abs" style="left:430px;top:900px;font-size:44px;font-weight:700;line-height:1.15;width:600px">Tu bot de WhatsApp<br><span class="or">responde por ti.</span></div>
<div class="abs" style="left:430px;top:1040px"><span class="btn" style="font-size:30px;display:block">Escríbeme al 0961228420</span></div>
""" + band())

# 5 VIE post (Lexa, vigencia pendiente) medidor en arco de 5 cupos
import math
dots = ''
for i in range(5):
    a = math.radians(180 + i*45)
    cx, cy = 450 + 380*math.cos(a), 450 + 380*math.sin(a)
    dots += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="48" fill="#E08A2E" stroke="#F5F1E8" stroke-width="8" style="filter:drop-shadow(0 0 22px #E08A2E)"/><text x="{cx:.0f}" y="{cy+17:.0f}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="50" fill="#0F2144">{i+1}</text>'
P['5-viernes-medidor'] = ('post', wm(-100,720,700) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · pase fundador</span></div>
<svg style="position:absolute;z-index:5;left:90px;top:230px" width="900" height="520" viewBox="0 0 900 520">
<path d="M70 450 A380 380 0 0 1 830 450" fill="none" stroke="#F5F1E8" stroke-opacity=".28" stroke-width="10" stroke-dasharray="4 18" stroke-linecap="round"/>""" + dots + """
<text x="450" y="420" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="330" fill="#F5F1E8" letter-spacing="-12">7</text></svg>
<h1 class="abs or" style="left:56px;top:790px;font-size:150px;letter-spacing:-6px;line-height:.95;width:968px;text-align:center">DÍAS GRATIS</h1>
<div class="abs" style="left:56px;top:965px;width:968px;text-align:center;font-size:44px;font-weight:700">Solo <span class="gold">5 cupos</span> fundadores</div>
<div class="abs" style="left:56px;top:1055px;width:968px;text-align:center"><span class="btn" style="font-size:36px;display:inline-block">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band())

# 6 SAB story (Edu Star personal) collage con cinta
def frame(img, l, t, w, h, rot, pos='50% 20%'):
    return f"""<div style="position:absolute;z-index:6;left:{l}px;top:{t}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);background:var(--cream);padding:16px 16px 16px;box-shadow:0 30px 70px rgba(0,0,0,.55)">
 <div style="width:100%;height:100%;background:url({img}) {pos}/cover"></div>
 <div style="position:absolute;left:{w//2-70}px;top:-26px;width:140px;height:50px;background:rgba(242,181,68,.85);transform:rotate(-4deg)"></div></div>"""
P['6-sabado-story-collage'] = ('story', fx(1080,1920,91,540,900,50) + """
<div class="abs" style="left:56px;top:96px"><span class="tag">Edu Star</span></div>
<h1 class="abs" style="left:52px;top:170px;font-size:150px;letter-spacing:-6px;line-height:.95">Constancia.</h1>
<div class="abs" style="left:56px;top:330px;font-size:44px;font-weight:600;color:var(--cream)">Un poco, <span class="or">todos los días.</span></div>
""" + frame('edu-hero.webp',50,470,520,700,-4) + frame('retrato2.webp',540,740,480,640,4.5,'50% 15%') + frame('hero2.webp',90,1230,430,300,-3) + """
<div class="abs" style="left:560px;top:1440px;z-index:9"><span class="btn" style="font-size:30px;display:block">Sígueme @eduustaar</span></div>
""" + band(210))

# 7 DOM post (Edu Star personal) notas adhesivas
def note(l, t, rot, n, w, col):
    return f"""<div style="position:absolute;z-index:6;left:{l}px;top:{t}px;width:300px;height:330px;background:{col};transform:rotate({rot}deg);box-shadow:0 26px 50px rgba(0,0,0,.5);padding:26px;color:#0F2144">
 <div style="width:70px;height:20px;background:rgba(15,33,68,.18);position:absolute;left:115px;top:-10px"></div>
 <div style="font-weight:800;font-size:150px;line-height:1;letter-spacing:-6px">{n}</div>
 <div style="font-weight:700;font-size:38px;line-height:1.1">{w}</div></div>"""
P['7-domingo-notas'] = ('post', fx(1080,1350,97,540,640,40) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Edu Star</span></div>
<h1 class="abs" style="left:52px;top:150px;font-size:118px;letter-spacing:-5px;line-height:.95">3 metas.<br><span class="or">Esta semana.</span></h1>
""" + note(60,430,-5,'1','Escríbela','#F5F1E8') + note(390,400,3,'2','Hazla pequeña','#F2B544') + note(720,450,-3,'3','Empieza el lunes','#E08A2E') + """
<img class="edu" src="edu-cut.webp" style="left:-30px;bottom:150px;height:400px;z-index:7">
<div class="abs" style="left:400px;top:960px;font-size:42px;font-weight:700;line-height:1.15;width:620px">Lo que no se escribe,<br><span class="or">se olvida.</span></div>
<div class="abs" style="left:400px;top:1080px"><span class="btn" style="font-size:30px;display:block">Guárdalo para el lunes</span></div>
""" + band())

async def main():
    out = os.path.join(BASE, 'out7'); os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name,(kind,inner) in P.items():
            h = 1350 if kind=='post' else 1920
            path = os.path.join(BASE, f'{name}.html'); open(path,'w').write(page7(inner,kind))
            pg = await b.new_page(viewport={'width':1080,'height':h}); await pg.goto('file://'+path)
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(out,f'{name}.png')); await pg.close()
            os.remove(path)
        await b.close()
asyncio.run(main())
