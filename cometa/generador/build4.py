import asyncio, os
from playwright.async_api import async_playwright
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py')).read().split("pieces = {}")[0]
exec(src)

# Semana 4 (26 oct - 1 nov 2026): tipografia detras del recorte, tira de negativos, chat que se repite,
# cintas cruzadas, calendario de 7 dias, polaroid con cinta, sol retro
X = """
.outl{-webkit-text-stroke:4px rgba(245,241,232,.6);color:transparent}
.sticker{position:absolute;z-index:9;background:var(--cream);color:var(--navy2);border-radius:34px;padding:28px 34px;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.strip{position:absolute;left:-60px;width:1200px;height:560px;background:#0a1530;z-index:6;transform:rotate(-4deg);box-shadow:0 40px 90px rgba(0,0,0,.55),0 0 0 3px rgba(242,181,68,.5)}
.hole{position:absolute;width:30px;height:20px;border-radius:5px;background:#2a3d6b}
.frm{position:absolute;top:70px;width:330px;height:420px;border:6px solid var(--or);border-radius:10px;overflow:hidden}
.tape{position:absolute;left:-200px;width:1500px;height:120px;display:flex;align-items:center;white-space:nowrap;font-weight:800;font-size:54px;letter-spacing:3px;color:var(--navy2)}
.day{position:absolute;width:128px;height:150px;border-radius:22px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:800}
.day small{font-size:20px;letter-spacing:2px;font-weight:700}
.day b{font-size:76px;line-height:1}
"""
CSS4 = CSS + X
def page4(inner, kind, bg=None):
    st = f' style="background:{bg}"' if bg else ''
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS4}</style></head><body><div class='c {kind}'{st}>{inner}</div></body></html>"

P = {}

# 1 LUN - HIPOTESIS A: titular GIGANTE DETRAS del recorte de Edu (texto envuelve a la persona)
P['1-lunes-la-ley'] = ('post', None, wm(560, 60, 700) + """
<div class="glow" style="width:760px;height:760px;left:260px;top:260px"></div>
<div class="abs" style="left:52px;top:36px;z-index:3;font-size:420px;font-weight:800;line-height:.80;letter-spacing:-18px" ><span class="outl">LA</span></div>
<div class="abs" style="left:40px;top:340px;z-index:3;font-size:370px;font-weight:800;line-height:.80;letter-spacing:-16px;color:var(--or);text-shadow:0 0 60px rgba(224,138,46,.5)">LEY</div>
<img class="edu" src="edu-cut.webp" style="left:520px;bottom:150px;height:990px;z-index:5">
<div class="abs" style="left:56px;top:790px;z-index:8;font-size:52px;font-weight:700;line-height:1.15;white-space:nowrap">en tu chat<br><span class="or">de Telegram.</span></div>
<div class="abs" style="left:56px;top:1010px;z-index:9;width:300px;font-size:30px;font-weight:600;line-height:1.25;color:var(--cream)">Cada respuesta<br>cita su artículo.</div>
<div class="abs" style="left:56px;top:1130px;z-index:9"><span class="btn" style="font-size:30px;display:block">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band())

# 2 MAR - HIPOTESIS B: composicion con UI/proceso (tira de negativos) en vez de tipografia detras
def frame(x, bg, size, px, py, n, word):
    return f"""<div class="frm" style="left:{x}px;top:50px;width:300px;height:400px;background-image:url('edu-cut.webp'),{bg};background-repeat:no-repeat,no-repeat;background-size:{size}px auto,cover;background-position:{px}px {py}px,0 0"></div>
<div style="position:absolute;left:{x+6}px;top:468px;font-size:30px;font-weight:700;color:var(--or);letter-spacing:3px">0{n}</div>
<div style="position:absolute;left:{x+6}px;top:502px;font-size:50px;font-weight:800;color:var(--cream);line-height:1">{word}</div>"""
holes = ''.join(f'<div class="hole" style="left:{20+i*62}px;top:12px"></div><div class="hole" style="left:{20+i*62}px;bottom:12px"></div>' for i in range(19))
P['2-martes-pregunta-busca-cita'] = ('post', None, fx(1080,1350,22,540,560,50) + """
<h1 class="abs" style="left:56px;top:70px;font-size:104px;z-index:8;letter-spacing:-4px;width:960px">Así responde<br><span class="or">Lexa.</span></h1>
<div class="strip" style="top:400px;height:600px;transform:rotate(-3deg)">""" + holes + frame(110,'linear-gradient(160deg,#35599f,#152C57)',700,-190,-30,1,'Pregunta.') + frame(450,'linear-gradient(160deg,#E08A2E,#b86a17)',540,-110,-290,2,'Busca.') + frame(790,'linear-gradient(160deg,#F5F1E8,#d9d3c2)',240,30,-6,3,'Cita.') + """</div>
<div class="abs" style="left:56px;top:1100px;z-index:9"><span class="btn" style="font-size:36px;display:block">Escribe <b>LEXA</b> al 0961228420</span></div>
""" + band())

# 3 MIE story - Star Studio bots: las mismas preguntas todos los dias (chat que se repite)
def inb(top, left, txt):
    return f'<div class="abs" style="left:{left}px;top:{top}px;width:620px"><div class="bub q" style="font-size:60px;font-weight:800;padding:26px 44px;display:inline-block">{txt}</div></div>'
def outb(top, txt):
    return f'<div class="abs" style="left:110px;top:{top}px"><div class="bub a" style="font-size:36px;padding:16px 30px;display:inline-block;background:var(--or);color:var(--navy2);border-color:var(--or);font-weight:800">{txt}</div></div>'
P['3-miercoles-story-mismas-preguntas'] = ('story', None, fx(1080,1920,33,540,1000,60) + """
<div class="abs" style="left:56px;top:110px;z-index:9"><span class="tag">Star Studio · bots de WhatsApp</span></div>
<h1 class="abs" style="left:56px;top:210px;font-size:128px;z-index:9;letter-spacing:-4px">Las mismas<br>preguntas.<br><span class="or">Cada día.</span></h1>
""" + inb(740, 56, '¿Precio?') + outb(880, 'Respondido') + inb(980, 56, '¿Horario?') + outb(1120, 'Respondido') + inb(1220, 56, '¿Dónde están?') + outb(1360, 'Respondido') + """
<div class="glow" style="width:800px;height:800px;right:-260px;top:900px"></div>
<img class="edu" src="edu-cut.webp" style="right:-150px;bottom:150px;height:980px;z-index:3">
<div class="abs" style="left:56px;top:1500px;z-index:9;font-size:50px;font-weight:800;line-height:1.1;white-space:nowrap">Tu bot las responde<br><span class="or">por ti.</span></div>
<div class="abs" style="left:56px;top:1640px;z-index:9"><span class="btn" style="font-size:38px;display:block">Escríbeme al 0961228420</span></div>
""" + band(0))

# 4 JUE post - Star Studio: cintas cruzadas (efecto nuevo: elementos que pasan DELANTE del recorte)
tx = "BOTS QUE VENDEN SOLOS  •  " * 6
P['4-jueves-cintas'] = ('post', None, fx(1080,1350,44,540,640,40) + """
<div class="glow" style="width:820px;height:820px;left:130px;top:330px"></div>
<h1 class="abs" style="left:56px;top:60px;font-size:108px;z-index:9;letter-spacing:-4px;line-height:.95">Atiende.<br>Vende.<br><span class="or">Descansa.</span></h1>
<div class="tape" style="top:520px;background:var(--or);transform:rotate(-9deg);z-index:4;box-shadow:0 20px 50px rgba(0,0,0,.4)">""" + tx + """</div>
<img class="edu" src="edu-cut.webp" style="right:30px;bottom:150px;height:950px;z-index:5">
<div class="tape" style="top:860px;background:var(--cream);transform:rotate(7deg);z-index:7;box-shadow:0 20px 50px rgba(0,0,0,.4);color:var(--navy2)">""" + "STAR STUDIO  •  EDU ESTRELLA  •  CAYAMBE  •  "*5 + """</div>
<div class="abs" style="left:56px;top:1060px;z-index:9"><span class="btn" style="font-size:36px;display:block">Escríbeme al 0961228420</span></div>
""" + band())

# 5 VIE post - calendario de 7 dias
days = ''
x0 = 56
for i in range(7):
    lit = (i == 0)
    st = 'background:var(--or);color:var(--navy2);box-shadow:0 0 50px rgba(224,138,46,.6)' if lit else 'border:4px solid rgba(245,241,232,.55);color:var(--cream);background:rgba(15,33,68,.55)'
    lab = 'HOY' if lit else 'DÍA'
    days += f'<div class="day" style="left:{x0+i*140}px;top:560px;z-index:8;{st}"><small>{lab}</small><b>{i+1}</b></div>'
P['5-viernes-7-dias'] = ('post', None, wm(520, 40, 760) + """
<div class="abs" style="left:56px;top:70px;z-index:8"><span class="tag">Abogados fundadores</span></div>
<div class="abs" style="left:44px;top:120px;z-index:3;font-size:300px;font-weight:800;line-height:.9;letter-spacing:-12px"><span class="outl">7 DÍAS</span></div>
<div class="abs" style="left:52px;top:370px;z-index:8;font-size:180px;font-weight:800;line-height:.9;letter-spacing:-7px;color:var(--or);text-shadow:0 0 50px rgba(224,138,46,.5)">GRATIS</div>
""" + days + """
<div class="glow" style="width:640px;height:640px;right:-150px;top:760px"></div>
<img class="edu" src="edu-cut.webp" style="right:-40px;bottom:150px;height:490px;z-index:6">
<div class="abs" style="left:56px;top:790px;z-index:8;font-size:46px;font-weight:700;line-height:1.2;width:560px">Solo <span class="or">5 cupos</span> para fundadores.</div>
<div class="abs" style="left:56px;top:1000px;z-index:9"><span class="btn" style="font-size:36px;display:block;width:520px">Escribe <b>LEXA</b><br>al 0961228420</span></div>
""" + band())

# 6 SAB story - polaroid con cinta (voz personal)
dots = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:6px;height:6px;border-radius:50%;background:rgba(242,181,68,.25)"></div>' for x in range(30,1080,90) for y in range(30,1700,90))
P['6-sabado-story-persona'] = ('story', None, dots + """
<h1 class="abs" style="left:56px;top:110px;font-size:118px;z-index:9;letter-spacing:-4px">Detrás de<br>Lexa hay<br><span class="or">una persona.</span></h1>
<div class="glow" style="width:900px;height:900px;left:90px;top:760px"></div>
<div style="position:absolute;z-index:6;left:150px;top:640px;width:800px;padding:36px 36px 150px;background:var(--cream);transform:rotate(-4deg);box-shadow:0 40px 100px rgba(0,0,0,.6)">
  <div style="width:728px;height:900px;background:url('retrato2.webp') no-repeat;background-size:cover;background-position:50% 8%"></div>
  <div style="position:absolute;left:40px;bottom:36px;font-size:54px;font-weight:800;color:var(--navy2);letter-spacing:-1px">Edu Estrella <span style="color:#b86a17;font-weight:600;font-size:34px">· Cayambe</span></div>
</div>
<div style="position:absolute;z-index:8;left:420px;top:600px;width:260px;height:80px;background:rgba(224,138,46,.88);transform:rotate(-8deg)"></div>
<div class="abs" style="left:56px;top:1620px;z-index:9;display:none"></div>
""" + band(0))

# 7 DOM post - sol retro
stripes = "repeating-linear-gradient(to bottom,#000 0,#000 34px,transparent 34px,transparent 50px)"
P['7-domingo-el-lunes'] = ('post', None, """
<div style="position:absolute;z-index:1;left:190px;top:330px;width:700px;height:350px;overflow:hidden"><div style="width:700px;height:700px;border-radius:50%;background:linear-gradient(180deg,#F2B544,#E08A2E)"></div></div>
<div style="position:absolute;z-index:1;left:190px;top:680px;width:700px;height:350px;overflow:hidden;-webkit-mask-image:""" + stripes + """"><div style="width:700px;height:700px;border-radius:50%;margin-top:-350px;background:linear-gradient(180deg,#E08A2E,#b3501f)"></div></div>
<div class="glow" style="width:900px;height:900px;left:90px;top:230px;opacity:.55"></div>
<h1 class="abs" style="left:56px;top:64px;font-size:124px;z-index:9;letter-spacing:-5px;line-height:.95">El lunes<br>se decide <span class="or">hoy.</span></h1>
<img class="edu" src="edu-cut.webp" style="left:290px;bottom:150px;height:870px;z-index:5">
<div class="abs" style="left:56px;top:1010px;z-index:9"><span class="btn" style="font-size:30px;display:block;line-height:1.2;padding:20px 28px">Guárdalo<br>para el<br>lunes</span></div>
""" + band())

async def main():
    out = os.path.join(BASE, 'out4'); os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None)
        for name,(kind,bg,inner) in P.items():
            h = 1350 if kind=='post' else 1920
            path = os.path.join(BASE, f'{name}.html'); open(path,'w').write(page4(inner,kind,bg))
            pg = await b.new_page(viewport={'width':1080,'height':h}); await pg.goto('file://'+path)
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=os.path.join(out,f'{name}.png')); await pg.close()
        await b.close()
asyncio.run(main())
