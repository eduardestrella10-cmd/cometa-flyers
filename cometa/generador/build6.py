import asyncio, os
from playwright.async_api import async_playwright
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read().split("pieces = {}")[0]
exec(src)

# Semana 6 (9-15 nov 2026): palabra tachada con trazo, foto dentro de letras gigantes, letrero neon,
# credencial colgante, cupon recortable con tijera, glitch RGB, brujula
X = """
.outl{-webkit-text-stroke:4px rgba(245,241,232,.6);color:transparent}
"""
CSS6 = CSS + X
def page6(inner, kind, bg=None):
    st = f' style="background:{bg}"' if bg else ''
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS6}</style></head><body><div class='c {kind}'{st}>{inner}</div></body></html>"
P = {}

# 1 LUN - Hipotesis A: palabra TACHADA con trazo de pincel (BUSCAR -> PREGUNTAR)
P['1-lunes-buscar-preguntar'] = ('post', None, fx(1080,1350,61,540,650,45) + """
<div class="glow" style="width:900px;height:420px;left:90px;top:430px"></div>
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · asistente legal</span></div>
<div class="abs outl" style="left:44px;top:140px;font-size:236px;font-weight:800;letter-spacing:-8px;line-height:1">BUSCAR</div>
<div class="abs" style="left:20px;top:238px;width:1040px;height:34px;border-radius:20px;background:linear-gradient(90deg,#E08A2E,#F2B544);transform:rotate(-3.2deg);box-shadow:0 0 50px rgba(224,138,46,.8);z-index:9"></div>
<div class="abs or" style="left:50px;top:400px;font-size:150px;font-weight:800;letter-spacing:-6px;line-height:1">PREGUNTAR</div>
<img class="edu" src="edu-cut.webp" style="left:600px;bottom:150px;height:640px;z-index:6">
<div class="abs" style="left:56px;top:700px;font-size:40px;font-weight:700;line-height:1.2;width:500px">Lexa responde<br>y <span class="or">cita el artículo.</span></div>
<div class="abs" style="left:56px;top:900px"><span class="btn" style="font-size:30px;display:block;line-height:1.2">Escribe <b>LEXA</b><br>al 0961228420</span></div>
""" + band())

# 2 MAR - Hipotesis B: FOTO DENTRO DE LETRAS gigantes (LE / XA)
P['2-martes-foto-en-letras'] = ('post', None, wm(700,60,520) + """
<div class="glow" style="width:800px;height:800px;left:140px;top:250px"></div>
<div class="abs" style="left:56px;top:64px"><span class="tag">Para abogados</span></div>
<div class="abs" style="left:30px;top:130px;width:1020px;font-size:540px;font-weight:800;line-height:.82;letter-spacing:-20px;
 background:url(hero2.webp) center 22%/cover;-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:5px #E08A2E;filter:drop-shadow(0 0 40px rgba(224,138,46,.45))">LE<br>XA</div>
<div class="abs" style="left:56px;top:1010px;font-size:40px;font-weight:700;line-height:1.2">Tu criterio. <span class="or">Su velocidad.</span></div>
<div class="abs" style="left:56px;top:1090px"><span class="btn" style="font-size:28px;display:block">Escribe LEXA al 0961228420</span></div>
""" + band())

# 3 MIE story (Star Studio, bots) - LETRERO NEON "ABIERTO"
P['3-miercoles-story-abierto'] = ('story', None, fx(1080,1920,73,540,900,50) + """
<div class="abs" style="left:56px;top:100px"><span class="tag">Star Studio · bots de WhatsApp</span></div>
<div style="position:absolute;z-index:6;left:120px;top:230px;width:840px;height:330px;border-radius:44px;border:12px solid #F2B544;display:flex;align-items:center;justify-content:center;
 box-shadow:0 0 30px #E08A2E,0 0 90px rgba(224,138,46,.8),inset 0 0 50px rgba(224,138,46,.55);background:rgba(15,33,68,.55)">
 <div style="font-size:200px;font-weight:800;letter-spacing:6px;color:#fff3dc;text-shadow:0 0 18px #F2B544,0 0 50px #E08A2E,0 0 110px #E08A2E">ABIERTO</div></div>
<div style="position:absolute;z-index:4;left:300px;top:130px;width:6px;height:110px;background:#F5F1E8;opacity:.5"></div>
<div style="position:absolute;z-index:4;left:780px;top:130px;width:6px;height:110px;background:#F5F1E8;opacity:.5"></div>
<h1 class="abs" style="left:56px;top:640px;font-size:96px;letter-spacing:-4px;line-height:.98">Tu negocio<br>atiende<br><span class="or">de noche también.</span></h1>
<img class="edu" src="edu-cut.webp" style="right:-30px;bottom:150px;height:860px;z-index:5">
<div style="position:absolute;left:0;right:0;top:1500px;height:270px;z-index:6;background:linear-gradient(180deg,rgba(15,33,68,0),rgba(15,33,68,.95) 80%)"></div>
<div class="abs" style="left:56px;top:1640px;z-index:9"><span class="btn" style="font-size:34px;display:block">Escríbeme al 0961228420</span></div>
""" + band(0))

# 4 JUE post (Star Studio) - CREDENCIAL colgante
P['4-jueves-credencial'] = ('post', None, fx(1080,1350,83,540,600,40) + """
<div style="position:absolute;z-index:3;left:470px;top:-30px;width:70px;height:330px;background:linear-gradient(90deg,#E08A2E,#F2B544);transform:rotate(3deg);transform-origin:50% 0;box-shadow:0 0 30px rgba(0,0,0,.4)"></div>
<div style="position:absolute;z-index:4;left:150px;top:230px;width:780px;height:790px;border-radius:44px;background:var(--cream);transform:rotate(-2.5deg);box-shadow:0 40px 90px rgba(0,0,0,.55);overflow:hidden">
  <div style="position:absolute;left:50%;top:22px;width:130px;height:26px;margin-left:-65px;border-radius:14px;background:#152C57"></div>
  <div style="position:absolute;left:0;right:0;top:80px;height:120px;background:#152C57;display:flex;align-items:center;justify-content:center"><img src="logo-star.webp" style="height:84px"></div>
  <img src="edu-cut.webp" style="position:absolute;left:230px;top:215px;height:430px">
  <div style="position:absolute;left:0;right:0;top:655px;text-align:center;color:#0F2144;font-weight:800;font-size:64px;letter-spacing:-2px;line-height:1">Edu Estrella</div>
  <div style="position:absolute;left:0;right:0;top:730px;text-align:center;color:#E08A2E;font-weight:700;font-size:36px;letter-spacing:3px;text-transform:uppercase">Creador de bots</div>
</div>
<div class="abs" style="left:56px;top:70px"><span class="tag">Star Studio</span></div>
<div class="abs" style="left:56px;top:1065px;font-size:40px;font-weight:700;line-height:1.2;z-index:9">Hablas con <span class="or">una persona,</span> no con una máquina.</div>
""" + band())

# 5 VIE post - CUPON recortable con tijera
P['5-viernes-cupon'] = ('post', None, wm(-100,700,700) + """
<div class="glow" style="width:900px;height:500px;left:90px;top:320px"></div>
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · pase fundador</span></div>
<div style="position:absolute;z-index:6;left:60px;top:190px;width:960px;height:640px;background:var(--or);border-radius:36px;transform:rotate(-2deg);box-shadow:0 40px 80px rgba(0,0,0,.5);border:6px dashed #0F2144;outline:14px solid var(--or);outline-offset:-0px">
  <div style="position:absolute;left:50px;top:40px;font-weight:800;font-size:46px;color:#0F2144;letter-spacing:3px">CUPÓN</div>
  <div style="position:absolute;left:44px;top:90px;font-weight:800;font-size:300px;line-height:1;color:#0F2144;letter-spacing:-12px">7</div>
  <div style="position:absolute;left:300px;top:150px;font-weight:800;font-size:112px;line-height:.95;color:#0F2144;letter-spacing:-4px">DÍAS<br>GRATIS</div>
  <div style="position:absolute;left:300px;top:400px;font-weight:700;font-size:40px;color:#0F2144;line-height:1.2">para abogados fundadores<br><b>5 cupos</b></div>
  <div style="position:absolute;left:50px;bottom:36px;font-weight:700;font-size:30px;color:#0F2144">Escribe LEXA al 0961228420</div>
</div>
<div style="position:absolute;z-index:9;left:30px;top:480px;font-size:76px;transform:rotate(180deg);filter:drop-shadow(0 6px 10px rgba(0,0,0,.5))">✂</div>
<img class="edu" src="edu-cut.webp" style="right:-20px;bottom:150px;height:470px;z-index:7">
<div class="abs" style="left:56px;top:900px;font-size:34px;font-weight:700;line-height:1.2;width:520px">Pruébala antes<br>de decidir.</div>
""" + band())

# 6 SAB story (Edu Star personal) - GLITCH RGB split
P['6-sabado-story-glitch'] = ('story', None, """
<img src="edu-hero.webp" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;object-position:50% 15%;z-index:1;filter:grayscale(1) contrast(1.15)">
<img src="edu-hero.webp" style="position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;object-position:50% 15%;z-index:2;transform:translateX(-14px);mix-blend-mode:screen;filter:grayscale(1) contrast(1.15) sepia(1) saturate(6) hue-rotate(-20deg);opacity:.55">
<div style="position:absolute;inset:0;z-index:3;background:#152C57;mix-blend-mode:multiply;opacity:.78"></div>
<div style="position:absolute;inset:0;z-index:4;background:linear-gradient(180deg,rgba(15,33,68,.6) 0%,rgba(15,33,68,0) 22%,rgba(15,33,68,0) 42%,rgba(15,33,68,.93) 62%,rgba(15,33,68,.98) 90%)"></div>
<div class="abs" style="left:56px;top:96px;z-index:9"><span class="tag">Edu Star</span></div>
<h1 class="abs" style="left:56px;top:1040px;z-index:9;font-size:150px;letter-spacing:-6px;line-height:.92">Hazlo<br><span class="or">hoy.</span></h1>
<div class="abs" style="left:56px;top:1420px;z-index:9;font-size:42px;font-weight:600;line-height:1.25">Lo perfecto llega<br>después de empezar.</div>
<div class="abs" style="left:56px;top:1625px;z-index:9"><span class="btn" style="font-size:32px;display:block">Sígueme en @eduustaar</span></div>
""" + band(0))

# 7 DOM post (Edu Star personal) - BRUJULA
import math
ticks = ''.join(f'<line x1="400" y1="40" x2="400" y2="{70 if i%3 else 96}" stroke="#F5F1E8" stroke-opacity="{.5 if i%3 else .9}" stroke-width="{3 if i%3 else 6}" transform="rotate({i*10} 400 400)"/>' for i in range(36))
comp = f"""<svg style="position:absolute;z-index:3;left:140px;top:240px" width="800" height="800" viewBox="0 0 800 800">
<circle cx="400" cy="400" r="380" fill="rgba(15,33,68,.65)" stroke="#E08A2E" stroke-width="14"/>
<circle cx="400" cy="400" r="330" fill="none" stroke="#F5F1E8" stroke-opacity=".25" stroke-width="2"/>
{ticks}
<text x="400" y="190" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="70" fill="#F2B544">N</text>
<text x="400" y="650" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="56" fill="#F5F1E8" fill-opacity=".6">S</text>
<text x="150" y="425" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="56" fill="#F5F1E8" fill-opacity=".6">O</text>
<text x="650" y="425" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="56" fill="#F5F1E8" fill-opacity=".6">E</text>
<polygon points="400,110 440,400 360,400" fill="#E08A2E" transform="rotate(18 400 400)"/>
<polygon points="400,690 440,400 360,400" fill="#F5F1E8" fill-opacity=".35" transform="rotate(18 400 400)"/>
<circle cx="400" cy="400" r="22" fill="#F2B544"/></svg>"""
P['7-domingo-brujula'] = ('post', None, fx(1080,1350,97,540,640,40) + """
<div class="glow" style="width:800px;height:800px;left:140px;top:240px"></div>
<h1 class="abs" style="left:56px;top:64px;z-index:9;font-size:112px;letter-spacing:-4px;line-height:.95">Elige tu<br><span class="or">rumbo.</span></h1>
""" + comp + """
<img class="edu" src="edu-cut.webp" style="left:620px;bottom:150px;height:560px;z-index:6">
<div class="abs" style="left:56px;top:1010px;z-index:9;font-size:36px;font-weight:600;line-height:1.25;width:520px">La semana empieza<br>mañana. <span class="or">Decide hoy.</span></div>
<div class="abs" style="left:56px;top:1120px;z-index:9"><span class="btn" style="font-size:28px;display:block">Guárdalo para el lunes</span></div>
""" + band())

async def main():
    out = os.path.join(BASE, 'out6'); os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name,(kind,bg,inner) in P.items():
            h = 1350 if kind=='post' else 1920
            path = os.path.join(BASE, f'{name}.html'); open(path,'w').write(page6(inner,kind,bg))
            pg = await b.new_page(viewport={'width':1080,'height':h}); await pg.goto('file://'+path)
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(out,f'{name}.png')); await pg.close()
            os.remove(path)
        await b.close()
asyncio.run(main())
