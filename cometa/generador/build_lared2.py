import asyncio, os, math
from playwright.async_api import async_playwright
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_lared.py')).read().split("P = {}")[0]
exec(src)
P = {}
CTA = lambda extra='': f'<div class="abs" style="left:56px;{extra}z-index:9"><span class="btn" style="font-size:30px;line-height:1.15;border-radius:30px;padding:16px 34px;display:block">Escribe <b>RED</b> y entérate primero</span></div>'

# 1 LUN (Hipotesis A: AFIRMACION misteriosa) dos ojos lima
P['1-lunes-algo-se-viene'] = ('post', None, f"""
<div class="grid"></div>
<div class="glow" style="left:90px;top:80px;width:900px;height:560px"></div>
<div class="dot" style="left:190px;top:210px;width:300px;height:300px;box-shadow:0 0 120px rgba(197,251,7,.7)"></div>
<div class="dot" style="left:590px;top:210px;width:300px;height:300px;box-shadow:0 0 120px rgba(197,251,7,.7)"></div>
<h1 class="abs" style="left:52px;top:640px;font-size:150px">Algo se viene<br><span class="l">a Cayambe.</span></h1>
{CTA('top:1070px;')}
""" + band())

# 2 MAR lima plano
P['2-martes-ya-casi'] = ('post', LIME, f"""
<div class="dot" style="left:600px;top:110px;width:170px;height:170px;background:#0A0A0A"></div>
<div class="dot" style="left:810px;top:110px;width:170px;height:170px;background:#0A0A0A"></div>
<div class="abs" style="left:40px;top:330px;font-weight:800;font-size:380px;letter-spacing:-22px;line-height:.8;color:#0A0A0A">YA<br>CASI.</div>
<div class="abs" style="left:56px;top:1010px;z-index:9"><span class="btn" style="background:#0A0A0A;color:{LIME};font-size:30px;line-height:1.15;border-radius:30px;padding:16px 34px;display:block">Escribe <b>RED</b> y entérate primero</span></div>
""" + band())

# 3 MIE story: cargando
P['3-miercoles-story-cargando'] = ('story', None, f"""
<div class="grid"></div><div class="glow" style="left:60px;top:700px;width:960px;height:700px"></div>
<h1 class="abs" style="left:52px;top:420px;font-size:170px;letter-spacing:-8px">Cargando<span class="l">…</span></h1>
<div style="position:absolute;z-index:6;left:70px;top:900px;width:940px;height:110px;border-radius:60px;border:6px solid {LIME};padding:12px">
 <div style="width:66%;height:100%;border-radius:50px;background:linear-gradient(90deg,#8fb800,{LIME});box-shadow:0 0 50px rgba(197,251,7,.8)"></div>
</div>
<div class="abs" style="left:70px;top:1090px;font-weight:700;font-size:56px;line-height:1.15">Algo bueno<br><span class="l">para Cayambe.</span></div>
{CTA('top:1420px;')}
""" + band(210))

# 4 JUE: documento tachado
def red(w): return f'<span style="display:inline-block;height:56px;width:{w}px;background:#0A0A0A;vertical-align:-6px;border-radius:6px"></span>'
P['4-jueves-confidencial'] = ('post', None, f"""
<div class="grid"></div><div class="glow" style="left:300px;top:500px;width:800px;height:700px"></div>
<div class="abs" style="left:56px;top:76px"><span class="tag">Confidencial</span></div>
<h1 class="abs" style="left:52px;top:160px;font-size:128px">Lo sabrás<br><span class="l">muy pronto.</span></h1>
<div style="position:absolute;z-index:6;left:90px;top:560px;width:900px;height:520px;transform:rotate(-3deg);background:#F4F4F0;color:#0A0A0A;border-radius:18px;padding:50px 56px;box-shadow:0 40px 70px rgba(0,0,0,.6)">
 <div style="font-weight:800;font-size:52px;line-height:2">Qué hacer {red(400)}</div>
 <div style="font-weight:800;font-size:52px;line-height:2">Qué comprar {red(360)}</div>
 <div style="font-weight:800;font-size:52px;line-height:2">Qué vivir {red(430)}</div>
 <div style="position:absolute;right:50px;bottom:36px;transform:rotate(-8deg);border:8px solid {LIME};background:#0A0A0A;color:{LIME};font-weight:800;font-size:50px;letter-spacing:5px;padding:6px 24px;border-radius:10px">EN CAYAMBE</div>
</div>
{CTA('top:1120px;')}
""" + band())

# 5 VIE (Hipotesis B: PREGUNTA) celular misterioso
P['5-viernes-que-hacemos'] = ('post', None, f"""
<div class="grid"></div>
<div class="glow" style="left:560px;top:380px;width:560px;height:700px"></div>
<h1 class="abs" style="left:52px;top:80px;font-size:108px;width:700px">¿Qué hacemos hoy en <span class="l">Cayambe?</span></h1>
<div style="position:absolute;z-index:5;left:660px;top:480px;width:360px;height:650px;border-radius:64px;border:10px solid #fff;background:#050505;transform:rotate(6deg);box-shadow:0 0 90px rgba(197,251,7,.45)">
 <div style="position:absolute;left:130px;top:22px;width:110px;height:26px;border-radius:14px;background:#222"></div>
 <div class="dot" style="left:70px;top:240px;width:80px;height:80px;box-shadow:0 0 40px rgba(197,251,7,.9)"></div>
 <div class="dot" style="left:194px;top:240px;width:80px;height:80px;box-shadow:0 0 40px rgba(197,251,7,.9)"></div>
</div>
<div class="abs" style="left:56px;top:700px;font-weight:700;font-size:56px;line-height:1.15;width:560px">Pronto tendrás<br><span class="l">la respuesta.</span></div>
{CTA('top:1000px;')}
""" + band())

# 6 SAB story: puerta entreabierta
P['6-sabado-story-puerta'] = ('story', None, f"""
<div class="grid"></div>
<svg class="abs" style="left:0;top:0;z-index:3" width="1080" height="1920"><defs><linearGradient id="bm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{LIME}" stop-opacity=".85"/><stop offset="1" stop-color="{LIME}" stop-opacity="0"/></linearGradient></defs>
<polygon points="520,520 520,1330 1080,1750 1080,1000" fill="url(#bm)" opacity=".55"/></svg>
<h1 class="abs" style="left:52px;top:130px;font-size:170px">Algo<br><span class="l">se abre.</span></h1>
<div style="position:absolute;z-index:5;left:150px;top:520px;width:370px;height:810px;border-radius:30px 30px 0 0;background:linear-gradient(90deg,#1b1b1b,#101010);border:4px solid #2a2a2a"></div>
<div style="position:absolute;z-index:4;left:520px;top:520px;width:46px;height:810px;background:{LIME};box-shadow:0 0 120px 40px rgba(197,251,7,.7)"></div>
<div class="dot" style="left:420px;top:900px;width:60px;height:60px;z-index:6;background:{LIME}"></div>
<div class="abs" style="left:56px;top:1400px;font-weight:700;font-size:58px;line-height:1.1">Muy pronto,<br><span class="l">en Cayambe.</span></div>
{CTA('top:1450px;left:560px;display:none;')}
<div class="abs" style="right:56px;top:1440px;z-index:9"><span class="btn" style="font-size:28px;line-height:1.15;border-radius:28px;padding:14px 28px;display:block">Escribe <b>RED</b><br>y entérate primero</span></div>
""" + band(210))

# 7 DOM post: se revela de a uno
lock = '<svg width="110" height="110" viewBox="0 0 24 24" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="1.6" stroke-linecap="round"><rect x="5" y="10.5" width="14" height="9.5" rx="2"/><path d="M8 10.5V7.8a4 4 0 0 1 8 0v2.7"/></svg>'
tiles=''
for i in range(6):
    if i==0:
        tiles+=f'<div style="height:230px;border-radius:30px;background:{LIME};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:170px;color:#0A0A0A;box-shadow:0 0 70px rgba(197,251,7,.7)">1</div>'
    else:
        tiles+=f'<div style="height:230px;border-radius:30px;border:4px dashed rgba(255,255,255,.25);display:flex;align-items:center;justify-content:center">{lock}</div>'
P['7-domingo-uno-por-uno'] = ('post', None, f"""
<div class="grid"></div>
<h1 class="abs" style="left:52px;top:80px;font-size:132px">Se revela<br><span class="l">de a uno.</span></h1>
<div style="position:absolute;z-index:5;left:56px;top:430px;width:968px;display:grid;grid-template-columns:repeat(3,1fr);gap:26px">{tiles}</div>
<div class="abs" style="left:56px;top:1000px;font-weight:700;font-size:46px">Cada novedad de LaRëd, a su tiempo.</div>
{CTA('top:1090px;')}
""" + band())

async def main():
    out=os.path.join(BASE,'out_lared2'); os.makedirs(out,exist_ok=True)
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
