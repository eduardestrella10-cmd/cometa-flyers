import asyncio, os, math, random
from playwright.async_api import async_playwright
BASE = os.path.dirname(os.path.abspath(__file__))
LIME = '#C5FB07'
CSS = f"""
@font-face{{font-family:'Poppins';font-weight:400;src:url('fonts/poppins-latin-400-normal.woff2')}}
@font-face{{font-family:'Poppins';font-weight:600;src:url('fonts/poppins-latin-600-normal.woff2')}}
@font-face{{font-family:'Poppins';font-weight:700;src:url('fonts/poppins-latin-700-normal.woff2')}}
@font-face{{font-family:'Poppins';font-weight:800;src:url('fonts/poppins-latin-800-normal.woff2')}}
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--lime:{LIME};--k:#0A0A0A;--w:#FFFFFF}}
body{{width:1080px;font-family:'Poppins',sans-serif;color:var(--w)}}
.c{{position:relative;width:1080px;overflow:hidden;background:var(--k)}}
.post{{height:1350px}}.story{{height:1920px}}
.abs{{position:absolute;z-index:8}}
h1{{font-weight:800;line-height:.95;letter-spacing:-4px}}
.l{{color:var(--lime)}}
.band{{position:absolute;left:0;right:0;height:150px;background:#000;border-top:6px solid var(--lime);display:flex;align-items:center;justify-content:space-between;padding:0 48px;z-index:20}}
.band img{{height:64px}}
.band .ct{{text-align:right;line-height:1.15}}
.band .wa{{font-weight:800;font-size:38px;color:#fff;letter-spacing:.5px}}
.band .sm{{font-weight:600;font-size:24px;color:var(--lime);letter-spacing:2px;text-transform:uppercase}}
.btn{{display:inline-block;background:var(--lime);color:#0A0A0A;font-weight:800;border-radius:999px;padding:20px 44px;font-size:38px;letter-spacing:-.5px}}
.tag{{display:inline-block;border:3px solid var(--lime);color:var(--lime);font-weight:700;font-size:26px;letter-spacing:3px;padding:10px 24px;border-radius:999px;text-transform:uppercase}}
.dot{{position:absolute;border-radius:50%;background:var(--lime)}}
.glow{{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(197,251,7,.45),transparent 68%);filter:blur(30px)}}
.grid{{position:absolute;inset:0;z-index:1;background-image:radial-gradient(rgba(255,255,255,.10) 2px,transparent 2.5px);background-size:54px 54px}}
"""
def band(bottom=0):
    return f'<div class="band" style="bottom:{bottom}px"><div style="display:flex;align-items:center;gap:26px"><img src="lared-logo.png"><div style="font-weight:600;font-size:21px;line-height:1.2;letter-spacing:2px;color:rgba(255,255,255,.75);text-transform:uppercase;border-left:3px solid #C5FB07;padding-left:20px">Un producto<br>de <b style="color:#fff">De Paseo</b></div></div><div class="ct"><div class="sm">WhatsApp</div><div class="wa">+593 95 907 8480</div></div></div>'
def page(inner, kind, bg=None):
    st = f' style="background:{bg}"' if bg else ''
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='c {kind}'{st}>{inner}</div></body></html>"
P = {}
inline = lambda h: f'<img src="lared-logo.png" style="height:{h}px;vertical-align:-{int(h*.12)}px">'

# 1 LUN (Hipotesis A: fondo NEGRO, logo protagonista)
P['1-lunes-negocio-en-red'] = ('post', None, f"""
<div class="grid"></div><div class="glow" style="left:380px;top:300px;width:800px;height:800px"></div>
<img class="abs" src="lared-e.png" style="right:70px;top:430px;height:740px;z-index:4">
<div class="abs" style="left:56px;top:76px"><span class="tag">Para negocios de Cayambe</span></div>
<h1 class="abs" style="left:52px;top:160px;font-size:132px">Tu negocio<br><span class="l">entra a la red.</span></h1>
<div class="abs" style="left:56px;top:860px;z-index:9"><span class="btn" style="display:block;font-size:36px;line-height:1.15;border-radius:36px;padding:22px 40px">Regístrate gratis<br><span style="font-weight:600;font-size:28px">en LaRëd</span></span></div>
""" + band())

# 2 MAR (Hipotesis B: fondo LIMA plano, tipografia gigante)
P['2-martes-gratis'] = ('post', LIME, f"""
<div class="dot" style="left:130px;top:120px;width:150px;height:150px;background:#0A0A0A"></div>
<div class="dot" style="left:340px;top:120px;width:150px;height:150px;background:#0A0A0A"></div>
<div class="abs" style="left:46px;top:300px;font-weight:800;font-size:330px;letter-spacing:-18px;line-height:.82;color:#0A0A0A">GRA<br>TIS</div>
<div class="abs" style="left:56px;top:900px;font-weight:800;font-size:76px;letter-spacing:-3px;line-height:1;color:#0A0A0A">para empezar.</div>
<div class="abs" style="right:56px;top:96px;z-index:9;text-align:right;font-weight:800;font-size:34px;line-height:1.15;color:#0A0A0A">Tu negocio<br>en LaRëd</div>
<div class="abs" style="left:56px;top:1030px;z-index:9"><span class="btn" style="background:#0A0A0A;color:{LIME};font-size:36px">Escríbenos y regístrate</span></div>
""" + band())

# 3 MIE story: cupon
perf = ''.join(f'<div class="dot" style="left:{x}px;top:0;width:34px;height:34px;background:#0A0A0A;margin-top:-17px"></div>' for x in range(30,820,70))
P['3-miercoles-story-cupon'] = ('story', None, f"""
<div class="grid"></div><div class="glow" style="left:100px;top:700px;width:900px;height:800px"></div>
<div class="abs" style="left:56px;top:110px"><span class="tag">Cupones</span></div>
<h1 class="abs" style="left:52px;top:200px;font-size:150px">Tus ofertas,<br><span class="l">a la vista.</span></h1>
<div style="position:absolute;z-index:6;left:100px;top:700px;width:880px;height:700px;transform:rotate(-4deg);filter:drop-shadow(0 40px 60px rgba(0,0,0,.6))">
 <div style="width:880px;height:700px;border-radius:44px;background:{LIME};color:#0A0A0A;position:relative;-webkit-mask:radial-gradient(circle 46px at 0 460px,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 46px at 100% 460px,transparent 98%,#000) right/51% 100% no-repeat">
  <div style="position:absolute;left:60px;top:56px;font-weight:700;font-size:34px;letter-spacing:8px">CUPÓN · LaRëd</div>
  <div style="position:absolute;left:56px;top:120px;font-weight:800;font-size:170px;letter-spacing:-8px;line-height:.92">TU<br>OFERTA</div>
  <div style="position:absolute;left:40px;right:40px;top:460px;border-top:6px dashed rgba(10,10,10,.6)"></div>
  <div style="position:absolute;left:60px;top:520px;font-weight:700;font-size:44px;line-height:1.2">Publícala en LaRëd.<br>Que Cayambe la encuentre.</div>
 </div>
</div>
<div class="abs" style="left:56px;top:1448px"><span class="btn">Regístrate gratis</span></div>
""" + band(210))

# 4 JUE post: entrada con QR decorativo
rnd = random.Random(7); cells=[]
N=21
def finder(x,y): return [(x+i,y+j) for i in range(7) for j in range(7) if i in(0,6) or j in(0,6) or (2<=i<=4 and 2<=j<=4)]
fs=set(finder(0,0)+finder(N-7,0)+finder(0,N-7))
for i in range(N):
    for j in range(N):
        inF = (i<8 and j<8) or (i>=N-8 and j<8) or (i<8 and j>=N-8)
        if (i,j) in fs or (not inF and rnd.random()<.48): cells.append((i,j))
cs=14
qr=''.join(f'<div style="position:absolute;left:{i*cs}px;top:{j*cs}px;width:{cs}px;height:{cs}px;background:#0A0A0A"></div>' for i,j in cells)
P['4-jueves-entradas'] = ('post', None, f"""
<div class="grid"></div><div class="glow" style="left:300px;top:500px;width:800px;height:700px"></div>
<div class="abs" style="left:56px;top:76px"><span class="tag">Eventos</span></div>
<h1 class="abs" style="left:52px;top:160px;font-size:128px">Vende tus<br><span class="l">entradas.</span></h1>
<div style="position:absolute;z-index:6;left:70px;top:560px;width:940px;height:540px;transform:rotate(3deg);filter:drop-shadow(0 40px 60px rgba(0,0,0,.6))">
 <div style="width:940px;height:540px;border-radius:40px;background:#fff;color:#0A0A0A;position:relative;-webkit-mask:radial-gradient(circle 40px at 600px 0,transparent 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 40px at 600px 100%,transparent 98%,#000) bottom/100% 51% no-repeat">
  <div style="position:absolute;left:50px;top:70px;font-weight:800;font-size:112px;letter-spacing:-5px;line-height:.9">ENTRA<span style="color:{LIME};-webkit-text-stroke:3px #0A0A0A">DA</span></div>
  <div style="position:absolute;left:60px;top:330px;font-weight:700;font-size:40px;line-height:1.2">Con código QR.<br>Desde LaRëd.</div>
  <div style="position:absolute;left:600px;top:40px;height:460px;border-left:6px dashed rgba(10,10,10,.5)"></div>
  <div style="position:absolute;left:635px;top:120px;width:{N*cs}px;height:{N*cs}px">{qr}</div>
 </div>
</div>
<div class="abs" style="left:56px;top:1112px;z-index:9"><span class="btn" style="font-size:28px;padding:12px 32px">Registra tu evento</span></div>
""" + band())

# 5 VIE post: red de puntos (invita y gana)
rr = random.Random(11)
nodes=[(540,770,74)]
for ring,(R,n,off) in enumerate([(205,6,.3),(350,10,.1)]):
    for i in range(n):
        a=2*math.pi*i/n+off+rr.uniform(-.12,.12); r=R+rr.uniform(-25,25)
        nodes.append((540+r*math.cos(a)*1.05,770+r*math.sin(a)*.9,rr.uniform(14,30)-ring*3))
lines=''.join(f'<line x1="540" y1="770" x2="{x:.0f}" y2="{y:.0f}" stroke="{LIME}" stroke-opacity=".5" stroke-width="3"/>' for x,y,_ in nodes[1:7])
lines+=''.join(f'<line x1="{nodes[1+i%6][0]:.0f}" y1="{nodes[1+i%6][1]:.0f}" x2="{nodes[i][0]:.0f}" y2="{nodes[i][1]:.0f}" stroke="{LIME}" stroke-opacity=".35" stroke-width="2.5"/>' for i in range(7,17))
circ=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*1.8:.0f}" fill="{LIME}" opacity=".16"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{LIME}"/>' for x,y,r in nodes)
P['5-viernes-invita'] = ('post', None, f"""
<div class="grid"></div>
<svg class="abs" style="left:0;top:0;z-index:3" width="1080" height="1200">{lines}{circ}</svg>
<div class="abs" style="left:56px;top:76px"><span class="tag">Invita y gana</span></div>
<h1 class="abs" style="left:52px;top:150px;font-size:150px;z-index:9;text-shadow:0 0 30px #000,0 0 60px #000">Invita.<br><span class="l">Gana.</span></h1>
<div class="abs" style="right:56px;top:1100px;z-index:9;text-align:right"><span class="btn" style="font-size:30px;padding:16px 36px">Súmate a la red</span></div>
""" + band())

# 6 SAB story: 3 pasos
def step(n,t,top):
    return f'<div class="abs" style="left:56px;top:{top}px;display:flex;align-items:center;gap:36px"><div style="font-weight:800;font-size:330px;letter-spacing:-18px;line-height:.8;color:transparent;-webkit-text-stroke:5px {LIME}">{n}</div><div style="font-weight:800;font-size:104px;letter-spacing:-4px;line-height:1">{t}</div></div>'
P['6-sabado-story-pasos'] = ('story', None, f"""
<div class="grid"></div><div class="glow" style="left:500px;top:900px;width:800px;height:800px"></div>
<div class="abs" style="left:56px;top:110px"><span class="tag">Así de simple</span></div>
<h1 class="abs" style="left:52px;top:200px;font-size:140px">Tres pasos.<br><span class="l">Cero costo.</span></h1>
{step('1','Regístrate',640)}{step('2','Publica',960)}{step('3','Conecta',1280)}
""" + band(210))

# 7 DOM post: organizadores
P['7-domingo-organizadores'] = ('post', None, f"""
<div class="grid"></div>
<div class="abs" style="left:610px;top:360px;font-weight:800;font-size:900px;line-height:.8;color:transparent;-webkit-text-stroke:6px {LIME};z-index:2">?</div>
<div class="dot" style="left:760px;top:1000px;width:120px;height:120px;z-index:3"></div>
<h1 class="abs" style="left:52px;top:80px;font-size:140px;text-shadow:0 0 40px #000">¿Organizas<br><span class="l">eventos?</span></h1>
<div class="abs" style="left:56px;top:700px;z-index:9;font-weight:800;font-size:58px;line-height:1.05;letter-spacing:-2px;text-shadow:0 0 30px #000">Tu panel de<br>organizador,<br><span class="l">gratis para empezar.</span></div>
<div class="abs" style="left:56px;top:1020px;z-index:9"><span class="btn" style="font-size:34px">Escríbenos hoy</span></div>
""" + band())

async def main():
    out=os.path.join(BASE,'out_lared'); os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name,(kind,bg,inner) in P.items():
            h=1350 if kind=='post' else 1920
            path=os.path.join(BASE,f'{name}.html'); open(path,'w').write(page(inner,kind,bg))
            pg=await b.new_page(viewport={'width':1080,'height':h}); await pg.goto('file://'+path)
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=os.path.join(out,f'{name}.png')); await pg.close(); os.remove(path)
        await b.close()
asyncio.run(main())
