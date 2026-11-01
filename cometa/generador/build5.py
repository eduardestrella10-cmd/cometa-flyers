import asyncio, os
from playwright.async_api import async_playwright
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read().split("pieces = {}")[0]
exec(src)

# Semana 5 (2-8 nov 2026): tipografia en perspectiva, doble exposicion, portal "0", split dia/noche diagonal,
# sello circular con texto en anillo, duotono a pantalla completa, escalera de 7 dias
X = """
.outl{-webkit-text-stroke:4px rgba(245,241,232,.6);color:transparent}
"""
CSS5 = CSS + X
def page5(inner, kind, bg=None):
    st = f' style="background:{bg}"' if bg else ''
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS5}</style></head><body><div class='c {kind}'{st}>{inner}</div></body></html>"

import base64, io
from PIL import Image
_b=io.BytesIO(); Image.open(os.path.join(BASE,'edu-cut.webp')).convert('RGBA').save(_b,'PNG'); B64=base64.b64encode(_b.getvalue()).decode()
P = {}

# 1 LUN - HIPOTESIS A: tipografia en PERSPECTIVA (sin rostro dominante) con Edu emergiendo
P['1-lunes-con-articulo'] = ('post', None, fx(1080,1350,51,540,700,45) + """
<div class="glow" style="width:900px;height:500px;left:90px;top:300px"></div>
<div class="abs" style="left:56px;top:70px;z-index:9"><span class="tag">Lexa · asistente legal</span></div>
<h1 class="abs" style="left:56px;top:150px;z-index:9;font-size:112px;letter-spacing:-4px;line-height:.95">Cada respuesta<br>cita su</h1>
<div style="position:absolute;left:0;top:330px;width:1080px;height:430px;perspective:620px;z-index:3;overflow:hidden">
  <div style="position:absolute;left:0;right:0;bottom:40px;transform-origin:50% 100%;transform:rotateX(40deg);text-align:center;font-weight:800;font-size:196px;line-height:.92;letter-spacing:-6px;color:var(--or);text-shadow:0 0 90px rgba(224,138,46,.6)">ARTÍCULO</div>
</div>
<div style="position:absolute;left:0;right:0;top:640px;height:260px;z-index:4;background:linear-gradient(180deg,rgba(15,33,68,0),rgba(15,33,68,.7))"></div>
<img class="edu" src="edu-cut.webp" style="left:610px;bottom:150px;height:520px;z-index:6">
<div class="abs" style="left:56px;top:820px;z-index:9;font-size:34px;font-weight:700;line-height:1.2">Sin inventar.<br><span class="or">Solo lo que dice la ley.</span></div>
<div class="abs" style="left:56px;top:1000px;z-index:9"><span class="btn" style="font-size:28px;display:block;line-height:1.2;padding:16px 28px">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band())

# 2 MAR - HIPOTESIS B: DOBLE EXPOSICION: retrato grande con las 8 leyes dentro de la silueta
leyes = ["CONSTITUCIÓN","COIP","COGEP","CÓDIGO CIVIL","TRABAJO","NIÑEZ","COFJ","LOGJCC"]
txt = ''.join(f'<div style="font-weight:800;font-size:62px;line-height:1.02;letter-spacing:-1px;color:{"#F2B544" if i%2==0 else "#F5F1E8"}">{(l+"  ")*3}</div>' for i,l in enumerate(leyes*3))
P['2-martes-8-leyes-dentro'] = ('post', None, wm(-100, 80, 700) + """
<div class="glow" style="width:800px;height:800px;left:240px;top:280px"></div>
<h1 class="abs" style="left:56px;top:64px;z-index:9;font-size:112px;letter-spacing:-4px;line-height:.95;width:960px">Tu criterio.<br><span class="or">+ 8 leyes.</span></h1>
<div style="position:absolute;left:400px;top:360px;width:640px;height:1048px;z-index:5">
  <img src="edu-cut.webp" style="position:absolute;inset:0;width:640px;height:1048px;filter:drop-shadow(0 0 40px rgba(224,138,46,.4))">
  <div style="position:absolute;inset:0;overflow:hidden;-webkit-mask-image:url(data:image/png;base64,B64);-webkit-mask-size:100% 100%;mask-image:url(data:image/png;base64,B64);mask-size:100% 100%;mix-blend-mode:screen;opacity:.75;transform:none">
    <div style="position:absolute;left:-10px;top:330px;width:900px">""" + txt + """</div>
  </div>
</div>
<div class="abs" style="left:56px;top:880px;z-index:9;font-size:34px;font-weight:700;line-height:1.2;width:300px">Cada respuesta<br><span class="or">cita su artículo.</span></div>
<div class="abs" style="left:56px;top:1010px;z-index:9"><span class="btn" style="font-size:28px;display:block;line-height:1.2">Escribe <b>LEXA</b><br>al 0961228420</span></div>
""" + band())

# 3 MIE story - Star Studio bots: portal "0" (anillo gigante = cero) con Edu saliendo
P['3-miercoles-story-cero'] = ('story', None, fx(1080,1920,63,540,1000,60) + """
<div class="abs" style="left:56px;top:100px;z-index:9"><span class="tag">Star Studio · bots de WhatsApp</span></div>
<div class="abs" style="left:40px;top:170px;z-index:9;font-size:400px;font-weight:800;line-height:1;letter-spacing:-12px;color:var(--or);text-shadow:0 0 70px rgba(224,138,46,.6)">0</div>
<h1 class="abs" style="left:330px;top:260px;z-index:9;font-size:84px;letter-spacing:-3px;line-height:.98">mensajes<br>sin<br>responder.</h1>
<div style="position:absolute;z-index:3;left:80px;top:640px;width:920px;height:1100px;border-radius:50%;border:90px solid var(--or);box-shadow:0 0 120px rgba(224,138,46,.55),inset 0 0 120px rgba(224,138,46,.35);background:radial-gradient(ellipse at 50% 40%,#2c4f94,#0F2144 75%)"></div>
<img class="edu" src="edu-cut.webp" style="left:200px;bottom:150px;height:1180px;z-index:5">
<div style="position:absolute;left:0;right:0;top:1380px;height:390px;z-index:6;background:linear-gradient(180deg,rgba(15,33,68,0),rgba(15,33,68,.95) 70%)"></div>
<div class="abs" style="left:56px;top:1500px;z-index:9;font-size:48px;font-weight:800;line-height:1.1">Tu bot de WhatsApp<br><span class="or">atiende por ti.</span></div>
<div class="abs" style="left:56px;top:1640px;z-index:9"><span class="btn" style="font-size:34px;display:block">Escríbeme al 0961228420</span></div>
""" + band(0))
# el "0" visual es el anillo; el titular lo completa

# 4 JUE post - Star Studio: split diagonal NOCHE / DIA
stars = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:#F2B544;opacity:.8;box-shadow:0 0 12px #F2B544"></div>' for x,y,s in [(80,520,6),(180,640,8),(300,560,5),(120,780,7),(260,900,6),(60,1000,5),(340,440,6),(230,380,7)])
P['4-jueves-noche-dia'] = ('post', None, """
<div style="position:absolute;inset:0;z-index:1;background:#F5F1E8;background:linear-gradient(160deg,#F5F1E8,#e9dfc8)"></div>
<div style="position:absolute;inset:0;z-index:2;clip-path:polygon(0 0,62% 0,38% 100%,0 100%);background:radial-gradient(700px 600px at 20% 40%,#24427f,#0F2144 70%)"></div>
<div style="position:absolute;z-index:3;left:70px;top:150px;width:150px;height:150px;border-radius:50%;background:#F5F1E8;box-shadow:0 0 60px rgba(245,241,232,.6)"></div>
<div style="position:absolute;z-index:3;left:110px;top:130px;width:150px;height:150px;border-radius:50%;background:#152C57"></div>
""" + stars + """
<div style="position:absolute;z-index:3;right:90px;top:120px;width:170px;height:170px;border-radius:50%;background:radial-gradient(circle,#F2B544,#E08A2E);box-shadow:0 0 90px rgba(224,138,46,.7)"></div>
<div class="glow" style="width:700px;height:700px;left:190px;top:400px;z-index:4"></div>
<img class="edu" src="edu-cut.webp" style="left:290px;bottom:150px;height:930px;z-index:6">
<div class="abs" style="left:56px;top:380px;z-index:9;font-size:70px;font-weight:800;line-height:.98;letter-spacing:-3px;color:var(--cream);width:300px">Tú<br>descansas.</div>
<div class="abs" style="right:56px;top:400px;z-index:9;font-size:72px;font-weight:800;line-height:.98;letter-spacing:-3px;color:var(--navy2);text-align:right;width:300px">Tu bot<br><span style="color:#c06a14">atiende.</span></div>
<div class="abs" style="right:56px;top:1010px;z-index:9"><span class="btn" style="font-size:32px;display:block;line-height:1.2;text-align:center">Escríbeme<br>al 0961228420</span></div>
""" + band())

# 5 VIE post - sello circular con texto en anillo
P['5-viernes-sello'] = ('post', None, wm(520, 40, 760) + """
<div class="glow" style="width:900px;height:900px;left:90px;top:230px"></div>
<h1 class="abs" style="left:56px;top:64px;z-index:9;font-size:112px;letter-spacing:-4px;line-height:.95">Pruébala<br><span class="or">gratis.</span></h1>
<svg class="abs" style="left:130px;top:270px;z-index:4;overflow:visible" width="820" height="820" viewBox="0 0 900 900">
  <defs><path id="c" d="M450,450 m-380,0 a380,380 0 1,1 760,0 a380,380 0 1,1 -760,0"/></defs>
  <circle cx="450" cy="450" r="440" fill="none" stroke="#E08A2E" stroke-width="6" stroke-dasharray="3 14" stroke-linecap="round"/>
  <circle cx="450" cy="450" r="320" fill="#152C57" stroke="#E08A2E" stroke-width="14"/>
  <text font-family="Poppins" font-weight="800" font-size="64" fill="#F5F1E8"><textPath href="#c" startOffset="0" textLength="2340" lengthAdjust="spacing">7 DÍAS GRATIS ★ 5 CUPOS FUNDADORES ★ </textPath></text>
</svg>
<div style="position:absolute;z-index:5;left:310px;top:470px;width:460px;height:460px;border-radius:50%;overflow:hidden;background:radial-gradient(circle at 50% 35%,#35599f,#1b3566 70%)"></div>
<div style="position:absolute;z-index:6;left:310px;top:320px;width:460px;height:610px;overflow:hidden;border-radius:0 0 230px 230px"><img src="edu-cut.webp" style="position:absolute;left:-30px;top:20px;width:520px"></div>
<div class="abs" style="left:56px;top:1110px;z-index:9"><span class="btn" style="font-size:30px;display:block;line-height:1.2;padding:16px 30px">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band())

# 6 SAB story (Edu Star personal) - duotono a pantalla completa + frase
P['6-sabado-story-empieza'] = ('story', None, """
<img src="edu-hero.webp" style="position:absolute;z-index:1;left:-120px;top:0;height:1920px;filter:grayscale(1) contrast(1.15) brightness(.9)">
<div style="position:absolute;inset:0;z-index:2;background:#152C57;mix-blend-mode:multiply;opacity:.8"></div>
<div style="position:absolute;inset:0;z-index:3;background:linear-gradient(180deg,rgba(15,33,68,.6) 0%,rgba(15,33,68,0) 20%,rgba(15,33,68,0) 40%,rgba(15,33,68,.92) 62%,rgba(15,33,68,.97) 90%)"></div>
<div style="position:absolute;inset:0;z-index:3;background:linear-gradient(0deg,rgba(224,138,46,.45),rgba(224,138,46,0) 40%);mix-blend-mode:screen"></div>
<div class="abs" style="left:56px;top:870px;z-index:9;font-size:300px;font-weight:800;line-height:.7;color:var(--or);text-shadow:0 0 60px rgba(224,138,46,.5)">“</div>
<h1 class="abs" style="left:56px;top:1060px;z-index:9;font-size:120px;letter-spacing:-5px;line-height:.95">Empieza<br>antes de<br>sentirte <span class="or">listo.</span></h1>
<div class="abs" style="left:56px;top:1500px;z-index:9;font-size:40px;font-weight:700;line-height:1.2">Edu Estrella<br><span class="or" style="font-size:34px;font-weight:600">Cayambe, Ecuador</span></div>
<div class="abs" style="left:56px;top:1640px;z-index:9"><span class="btn" style="font-size:32px;display:block">Sígueme en @eduustaar</span></div>
""" + band(0))

# 7 DOM post (Edu Star personal) - escalera de 7 escalones
dias = ['L','M','M','J','V','S','D']
steps = ''
for i,d in enumerate(dias):
    h = 110 + i*92
    last = (i == 6)
    bg = 'background:var(--or);color:var(--navy2);box-shadow:0 0 60px rgba(224,138,46,.55)' if last else 'background:linear-gradient(180deg,#35599f,#1b3566);color:var(--cream);border:3px solid rgba(245,241,232,.35)'
    steps += f'<div style="position:absolute;z-index:4;left:{56+i*142}px;bottom:150px;width:142px;height:{h}px;border-radius:14px 14px 0 0;{bg};display:flex;align-items:flex-start;justify-content:center;padding-top:14px;font-weight:800;font-size:50px">{d}</div>'
P['7-domingo-escalera'] = ('post', None, fx(1080,1350,77,800,500,40) + """
<h1 class="abs" style="left:56px;top:70px;z-index:9;font-size:112px;letter-spacing:-4px;line-height:.95">Un escalón<br><span class="or">por día.</span></h1>
<div class="glow" style="width:700px;height:700px;right:-120px;top:230px"></div>
""" + steps + """
<img class="edu" src="edu-cut.webp" style="left:760px;bottom:" style2="" >
""".replace('<img class="edu" src="edu-cut.webp" style="left:760px;bottom:" style2="" >', '<img class="edu" src="edu-cut.webp" style="left:760px;bottom:' + str(150+110+6*92-40) + 'px;height:520px;z-index:3;-webkit-mask-image:linear-gradient(180deg,#000 80%,transparent 99%)">') + """
<div class="abs" style="left:56px;top:330px;z-index:9;font-size:36px;font-weight:600;line-height:1.25;width:520px">Lo grande se arma<br>con lo pequeño.</div>
<div class="abs" style="left:56px;top:470px;z-index:9"><span class="btn" style="font-size:30px;display:block">Guárdalo para el lunes</span></div>
""" + band())

async def main():
    out = os.path.join(BASE, 'out5'); os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') and os.path.isfile('/opt/pw-browsers/chromium') else None)
        for name,(kind,bg,inner) in P.items():
            h = 1350 if kind=='post' else 1920
            path = os.path.join(BASE, f'{name}.html'); open(path,'w').write(page5(inner,kind,bg).replace('B64',B64))
            pg = await b.new_page(viewport={'width':1080,'height':h}); await pg.goto('file://'+path)
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(out,f'{name}.png')); await pg.close()
            os.remove(path)
        await b.close()
asyncio.run(main())
