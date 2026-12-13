import asyncio, os, math, random
from playwright.async_api import async_playwright
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read().split("pieces = {}")[0]
exec(src)

# Semana 9 (14-20 dic 2026): keycap 3D con el CTA como protagonista, sello de goma con textura, menu de botones de bot,
# luces de navidad con bokeh, candado abierto 3D, calendario de diciembre con dias tachados, sobre con sello de cera
def page9(inner, kind):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='c {kind}'>{inner}</div></body></html>"
P = {}

# 1 LUN (Hipotesis A: CTA PROTAGONISTA) keycap gigante LEXA
layers = ''.join(f'<div style="position:absolute;left:0;top:{i}px;width:640px;height:420px;border-radius:70px;background:#B86A18"></div>' for i in range(0,46,3))
P['1-lunes-keycap'] = ('post', fx(1080,1350,301,540,720,60) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · asistente legal</span></div>
<h1 class="abs" style="left:52px;top:150px;font-size:130px;letter-spacing:-5px;line-height:.95">Una palabra.<br><span class="or">Nada más.</span></h1>
<div style="position:absolute;z-index:6;left:200px;top:560px;width:640px;height:470px;transform:rotate(-4deg)">
 <div style="position:absolute;left:0;top:70px;width:640px;height:420px;border-radius:70px;background:#000;opacity:.45;filter:blur(30px)"></div>
 """ + layers + """
 <div style="position:absolute;left:0;top:0;width:640px;height:420px;border-radius:70px;background:linear-gradient(180deg,#F5B54C,#E08A2E);box-shadow:inset 0 6px 0 rgba(255,255,255,.45),0 0 90px rgba(224,138,46,.55)">
  <div style="position:absolute;left:44px;top:44px;right:44px;bottom:44px;border-radius:44px;background:linear-gradient(180deg,#E9962F,#D07A1E);box-shadow:inset 0 8px 24px rgba(0,0,0,.18);text-align:center;line-height:330px;font-weight:800;font-size:150px;letter-spacing:-4px;color:#0F2144">LEXA</div>
 </div>
</div>
<img class="edu" src="edu-cut.webp" style="left:-60px;bottom:150px;height:560px;z-index:7">
<div style="position:absolute;z-index:9;right:50px;top:1090px;text-align:right"><span style="font-size:40px;font-weight:700;line-height:1.2;display:block">Escríbela al <span class="or">0961228420</span></span></div>
""" + band())

# 2 MAR (Hipotesis B: CTA DISCRETO) sello de goma con textura
P['2-martes-sello'] = ('post', fx(1080,1350,311,700,650,40) + """
<svg width="0" height="0" style="position:absolute"><defs><filter id="ink" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.6 1.5" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter></defs></svg>
<div class="abs" style="left:56px;top:70px"><span class="tag">Para abogados</span></div>
<div style="position:absolute;z-index:4;left:40px;top:200px;width:620px;height:760px;background:var(--cream);border-radius:16px;transform:rotate(-4deg);box-shadow:0 40px 80px rgba(0,0,0,.5)">
 <div style="position:absolute;left:50px;top:60px;width:300px;height:22px;border-radius:11px;background:#0F2144;opacity:.8"></div>
 """ + ''.join(f'<div style="position:absolute;left:50px;top:{130+i*52}px;width:{w}px;height:16px;border-radius:8px;background:#0F2144;opacity:.35"></div>' for i,w in enumerate([500,520,460,510,430,500,470,380])) + """
</div>
<div style="position:absolute;z-index:6;left:80px;top:540px;transform:rotate(-10deg);filter:url(#ink)">
 <div style="border:16px solid #E08A2E;border-radius:32px;padding:14px 34px;color:#E08A2E;font-weight:800;font-size:96px;letter-spacing:-2px;line-height:1.05;background:rgba(245,241,232,.0)">CON<br>ARTÍCULO</div>
</div>
<img class="edu" src="edu-cut.webp" style="right:-50px;bottom:150px;height:900px;z-index:7">
<h1 class="abs" style="left:52px;top:1000px;font-size:74px;letter-spacing:-3px;line-height:1">Respuesta <span class="or">sellada.</span></h1>
<div class="abs" style="left:56px;top:1090px;font-size:30px;font-weight:600;color:var(--cream);opacity:.9">Escribe LEXA al 0961228420</div>
""" + band())

# 3 MIE story (Star Studio bots) menu de botones de bot + toque
def opt(top, n, t, tap=False):
    ring = '<div style="position:absolute;right:50px;top:30px;width:70px;height:70px;border-radius:50%;background:rgba(224,138,46,.55);box-shadow:0 0 0 22px rgba(224,138,46,.25),0 0 0 48px rgba(224,138,46,.12)"></div>' if tap else ''
    bg = 'linear-gradient(135deg,#F5B54C,#E08A2E)' if tap else 'rgba(245,241,232,.97)'
    return f"""<div style="position:absolute;z-index:6;left:70px;right:70px;top:{top}px;height:150px;border-radius:75px;background:{bg};color:#0F2144;box-shadow:0 20px 50px rgba(0,0,0,.45);display:flex;align-items:center;padding-left:40px;gap:30px">
 <div style="width:84px;height:84px;border-radius:50%;background:#0F2144;color:#F2B544;font-weight:800;font-size:48px;text-align:center;line-height:84px">{n}</div><div style="font-weight:800;font-size:58px;letter-spacing:-1px">{t}</div>{ring}</div>"""
P['3-miercoles-story-menu'] = ('story', fx(1080,1920,321,540,1000,70) + """
<div class="abs" style="left:56px;top:96px"><span class="tag">Star Studio · bots de WhatsApp</span></div>
<h1 class="abs" style="left:52px;top:180px;font-size:150px;letter-spacing:-6px;line-height:.95">Elige<br><span class="or">una opción.</span></h1>
""" + opt(640,1,'Precios') + opt(830,2,'Horarios') + opt(1020,3,'Ubicación',True) + """
<img class="edu" src="edu-cut.webp" style="right:-70px;bottom:210px;height:560px;z-index:4">
<div class="abs" style="left:56px;top:1290px;z-index:9;font-size:44px;font-weight:700;line-height:1.15;width:560px">Tu bot atiende<br><span class="or">a cada cliente.</span></div>
<div style="position:absolute;z-index:9;left:56px;top:1480px"><span class="btn" style="font-size:30px;display:block;padding:12px 30px">Escríbeme al 0961228420</span></div>
""" + band(0))

# 4 JUE post (Star Studio) luces de navidad + bokeh
rb = random.Random(9)
bokeh = ''.join(f'<div style="position:absolute;z-index:2;left:{rb.randint(-40,1040)}px;top:{rb.randint(120,1100)}px;width:{s}px;height:{s}px;border-radius:50%;background:rgba({c},.{a});filter:blur({s//12}px)"></div>' for s,c,a in [(rb.randint(40,140),rb.choice(['242,181,68','224,138,46','245,241,232']),rb.randint(10,28)) for _ in range(26)])
bulbs=''; path=''
pts=[(x, 110+ 70*math.sin(x/1080*math.pi*3.2)+ (x/1080)*30) for x in range(-20,1120,12)]
path='M'+' L'.join(f'{x},{y:.0f}' for x,y in pts)
for i,x in enumerate(range(30,1080,115)):
    y = 110+70*math.sin(x/1080*math.pi*3.2)+(x/1080)*30
    col = '#F2B544' if i%2==0 else '#E08A2E'
    bulbs += f'<circle cx="{x}" cy="{y+38:.0f}" r="64" fill="{col}" opacity=".28" filter="url(#bl)"/><rect x="{x-7}" y="{y-2:.0f}" width="14" height="22" rx="3" fill="#2a4b88"/><ellipse cx="{x}" cy="{y+40:.0f}" rx="17" ry="25" fill="{col}"/><ellipse cx="{x-5}" cy="{y+32:.0f}" rx="5" ry="8" fill="#fff" opacity=".7"/>'
P['4-jueves-luces'] = ('post', bokeh + f"""
<svg class="abs" style="left:0;top:0;z-index:3;overflow:visible" width="1080" height="260" viewBox="0 0 1080 260"><defs><filter id="bl" x="-300%" y="-300%" width="700%" height="700%"><feGaussianBlur stdDeviation="18"/></filter></defs><path d="{path}" stroke="#0a1530" stroke-width="5" fill="none"/>{bulbs}</svg>
<div class="abs" style="left:56px;top:290px"><span class="tag">Star Studio</span></div>
<img class="edu" src="edu-cut.webp" style="right:-20px;bottom:150px;height:900px;z-index:4">
<h1 class="abs" style="left:52px;top:390px;font-size:128px;letter-spacing:-5px;line-height:.95;width:700px">Diciembre<br>no cierra.<br><span class="or">Tu bot atiende.</span></h1>
<div style="position:absolute;z-index:9;left:56px;top:1040px"><span class="btn" style="font-size:36px;display:block">Escríbeme al 0961228420</span></div>
""" + band())

# 5 VIE post (Lexa, vigencia pendiente) candado abierto 3D
P['5-viernes-candado'] = ('post', fx(1080,1350,331,540,520,60) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Lexa · pase fundador</span></div>
<svg style="position:absolute;z-index:5;left:308px;top:110px" width="464" height="496" viewBox="0 0 580 620" ><defs>
<linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7C25E"/><stop offset="1" stop-color="#C9731A"/></linearGradient>
<linearGradient id="gs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E9EEF8"/><stop offset=".5" stop-color="#9CB0D6"/><stop offset="1" stop-color="#DCE4F3"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="22"/></filter></defs>
<ellipse cx="290" cy="360" rx="260" ry="240" fill="#E08A2E" opacity=".45" filter="url(#gl)"/>
<path d="M150 300 V190 a110 110 0 0 1 220 0 v30" stroke="url(#gs)" stroke-width="56" fill="none" stroke-linecap="round" transform="rotate(-22 370 300)"/>
<rect x="70" y="290" width="440" height="300" rx="52" fill="#8f500f"/><rect x="70" y="280" width="440" height="300" rx="52" fill="url(#gb)"/>
<rect x="84" y="290" width="412" height="8" rx="4" fill="#fff" opacity=".35"/>
<circle cx="290" cy="410" r="40" fill="#0F2144"/><rect x="278" y="420" width="24" height="90" rx="10" fill="#0F2144"/></svg>
<h1 class="abs" style="left:56px;top:640px;width:968px;text-align:center;font-size:160px;letter-spacing:-7px;line-height:.9">7 DÍAS <span class="or">GRATIS</span></h1>
<div class="abs" style="left:56px;top:955px;width:968px;text-align:center;font-size:44px;font-weight:700">Abre Lexa con <span class="gold">5 cupos</span> fundadores</div>
<div class="abs" style="left:56px;top:1050px;width:968px;text-align:center"><span class="btn" style="font-size:36px;display:inline-block">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band())

# 6 SAB story (Edu Star personal) calendario de diciembre con dias tachados
cells=''
names='LMMJVSD'
for i,n in enumerate(names):
    cells += f'<div style="position:absolute;left:{i*128}px;top:0;width:128px;text-align:center;font-weight:700;font-size:30px;color:#F2B544;letter-spacing:2px">{n}</div>'
for d in range(1,32):
    idx = d-1+1  # dic 1 = martes -> columna 1
    col=idx%7; row=idx//7
    x=col*128; y=60+row*112
    if d<=19:
        cells += f'<div style="position:absolute;left:{x}px;top:{y}px;width:128px;height:100px;text-align:center;line-height:100px;font-weight:600;font-size:48px;color:rgba(245,241,232,.35)">{d}<svg style="position:absolute;left:24px;top:14px" width="80" height="72" viewBox="0 0 80 72"><path d="M6 8 L74 64 M74 8 L6 64" stroke="#E08A2E" stroke-width="7" stroke-linecap="round" opacity=".9"/></svg></div>'
    else:
        cells += f'<div style="position:absolute;left:{x+10}px;top:{y}px;width:108px;height:100px;border-radius:24px;background:linear-gradient(180deg,#F5B54C,#E08A2E);text-align:center;line-height:100px;font-weight:800;font-size:54px;color:#0F2144;box-shadow:0 0 30px rgba(224,138,46,.6)">{d}</div>'
P['6-sabado-story-calendario'] = ('story', fx(1080,1920,341,540,900,70) + """
<div class="abs" style="left:56px;top:96px"><span class="tag">Edu Star</span></div>
<h1 class="abs" style="left:52px;top:180px;font-size:170px;letter-spacing:-7px;line-height:.9">Quedan<br><span class="or">12 días.</span></h1>
<div style="position:absolute;z-index:6;left:92px;top:640px;width:896px;height:560px;padding:0;">""" + cells + """</div>
<img class="edu" src="edu-cut.webp" style="right:-50px;bottom:210px;height:480px;z-index:7">
<div class="abs" style="left:56px;top:1390px;z-index:9;font-size:56px;font-weight:700;line-height:1.1;width:600px">Del año.<br><span class="or">Úsalos.</span></div>
<div style="position:absolute;z-index:9;left:56px;top:1620px"><span class="btn" style="font-size:30px;display:block;padding:12px 30px">Sígueme @eduustaar</span></div>
""" + band(0))

# 7 DOM post (Edu Star personal) sobre con sello de cera
P['7-domingo-sobre'] = ('post', fx(1080,1350,351,540,560,50) + """
<div class="abs" style="left:56px;top:70px"><span class="tag">Edu Star</span></div>
<h1 class="abs" style="left:52px;top:150px;font-size:150px;letter-spacing:-6px;line-height:.92">Querido<br><span class="or">2027:</span></h1>
<div style="position:absolute;z-index:5;left:60px;top:560px;width:600px;height:420px;background:linear-gradient(180deg,#F5F1E8,#E4DCC8);border-radius:14px;transform:rotate(-5deg);box-shadow:0 36px 70px rgba(0,0,0,.55)">
 <svg width="600" height="420" style="position:absolute;left:0;top:0"><path d="M0 0 L300 250 L600 0" stroke="#bfb494" stroke-width="3" fill="rgba(0,0,0,.04)"/><path d="M0 420 L240 200 M600 420 L360 200" stroke="#cfc5a8" stroke-width="2"/></svg>
 <div style="position:absolute;left:236px;top:176px;width:130px;height:130px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#F2A24A,#E08A2E 55%,#9a560f);box-shadow:0 10px 24px rgba(0,0,0,.45),inset 0 0 0 8px rgba(255,255,255,.10)">
  <img src="logo-star-icon.png" style="position:absolute;left:25px;top:25px;width:80px;filter:brightness(0.35) saturate(1.2);opacity:.85"></div>
</div>
<img class="edu" src="edu-cut.webp" style="right:-40px;bottom:150px;height:900px;z-index:7">
<div class="abs" style="left:56px;top:1040px;font-size:48px;font-weight:700;line-height:1.15">Escríbele lo que<br><span class="or">vas a lograr.</span></div>
<div style="position:absolute;z-index:9;left:56px;top:1180px;display:none"></div>
""" + band())

async def main():
    out = os.path.join(BASE, 'out9'); os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name,(kind,inner) in P.items():
            h = 1350 if kind=='post' else 1920
            path = os.path.join(BASE, f'{name}.html'); open(path,'w').write(page9(inner,kind))
            pg = await b.new_page(viewport={'width':1080,'height':h}); await pg.goto('file://'+path)
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(out,f'{name}.png')); await pg.close()
            os.remove(path)
        await b.close()
asyncio.run(main())
