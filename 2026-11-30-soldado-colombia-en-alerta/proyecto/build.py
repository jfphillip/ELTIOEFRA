"""Soldado / Colombia en alerta (2026-11-30) — page built on herramientas/hf_base.py"""
import json, sys
sys.path.insert(0, "/home/user/ELTIOEFRA/herramientas")
from hf_base import Video
W = sys.argv[1]
# merge "Villa Vicencio" -> "Villavicencio" before loading
w = json.load(open(f"{W}/words.json")); out = []
for x in w:
    if x["text"].startswith("Vicencio") and out and out[-1]["text"] == "Villa":
        out[-1] = {"text": "Villavicencio", "start": out[-1]["start"], "end": x["end"]}; continue
    out.append(x)
json.dump(out, open(f"{W}/words.json", "w"))

CSS = '''
#hook{left:70px;right:130px;top:250px}
#bar{left:70px;top:150px}
#ruta{left:70px;right:130px;top:250px}
#ruta .st{display:flex;align-items:center;gap:18px;margin-bottom:14px}
#ruta .k{background:rgba(6,12,32,.92);color:#FFD400;font:900 34px "IDB";letter-spacing:.1em;padding:10px 18px;border-radius:10px;min-width:150px;text-align:center}
#ruta .pl{background:#E4002B;color:#fff;font:900 60px "IDB";padding:12px 26px;border-radius:12px}
#trib{inset:0;z-index:9}
#trib .bgt{position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#1b2233 0%,#05070d 70%)}
#trib .box{position:absolute;left:70px;right:130px;top:430px;text-align:center}
#trib .rib{width:90px;height:120px;margin:0 auto 26px;position:relative}
#trib .rib:before,#trib .rib:after{content:"";position:absolute;top:0;width:34px;height:120px;background:#111;border:4px solid #444;border-radius:4px}
#trib .rib:before{left:10px;transform:rotate(-22deg)}#trib .rib:after{right:10px;transform:rotate(22deg)}
#trib .mem{color:#FFD400;font:800 38px "IDX";letter-spacing:.35em}
#trib .rank{color:#d7dbe4;font:700 44px "IB";margin-top:26px}
#trib .name{color:#fff;font:900 80px/1.05 "IDB";margin-top:10px}
#trib .line{width:360px;height:6px;margin:34px auto;display:flex;border-radius:3px;overflow:hidden}
#trib .conf{color:#c9ced8;font:600 36px/1.3 "IS"}
#ret{left:0;right:0;top:0;bottom:0}
#ret .stamp{top:300px}
#ret .chip{position:absolute;left:50%;top:470px;background:#FFD400;color:#0b1430;font:900 50px "IDB";padding:12px 26px;border-radius:12px;white-space:nowrap}
#ante,#pres{left:70px;right:130px;top:250px;text-align:center}
#pres .k{display:inline-block;background:rgba(6,12,32,.92);color:#fff;font:900 46px "IDB";letter-spacing:.08em;padding:10px 24px;border-radius:10px}
#pres .pp{color:#FFD400;font:900 92px "IDB";white-space:nowrap;-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 8px 30px rgba(0,0,0,.6);margin-top:6px}
#fuerte{left:0;right:0;top:0;bottom:0}
#fuerte .big{position:absolute;left:70px;right:130px;text-align:center;color:#FFD400;font:900 140px "IDB";-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6)}
#xl{left:70px;right:130px;top:280px}
#xl .vt{color:#FFD400;font:900 40px "IDB";letter-spacing:.1em;margin-bottom:12px;text-shadow:0 3px 10px #000}
#xl .row{display:flex;align-items:center;gap:20px;background:rgba(6,12,32,.9);border-radius:14px;padding:14px 24px;margin-bottom:12px;color:#fff;font:900 58px "IDB"}
#xl .ic{width:66px;height:66px;border-radius:50%;background:#E4002B;display:flex;align-items:center;justify-content:center;font:900 42px "IDB";flex:none}
'''
v = Video(W, fixes={"salto": "saldo"}, extra_css=CSS)
S = v.secs; SE = v.speech_end; at = v.at

# HOOK 0-5 s: photo + headline, hit at 0
H1 = S["lugares"][0]
v.el(v.clip("cutH", 0.0, H1, '<img id="imcutH" src="assets/img/p1.jpg" style="object-position:40% 45%"><div class="shade"></div>', "cut", 2))
v.js(f'cut("#cutH","#imcutH",0,{H1:.3f},0,-3);'); v.flash(H1)
v.el(v.clip("hook", 0.0, H1, '<div id="hk1" class="kick">● COLOMBIA EN ALERTA</div><div id="hk2" class="h">La violencia <span class="y">no da tregua</span></div><div id="hk3" class="s">El terrorismo desafía la autoridad del Estado</div>', "card", 4))
v.js('tl.fromTo("#hk1",{x:-300,opacity:0},{x:0,opacity:1,duration:.18,ease:"power3.out"},0);')
v.js('tl.fromTo("#hk2",{scale:1.6,opacity:0},{scale:1,opacity:1,duration:.22,ease:"power4.out"},0.05);')
t = at("terrorismo"); v.js(f'tl.fromTo("#hk3",{{y:30,opacity:0}},{{y:0,opacity:1,duration:.2}},{t:.3f});'); v.sfx("swipe", t)
v.js(f'tl.fromTo("#hook",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{at("amenaza"):.3f});'); v.sfx("hit", 0.0)
v.el(v.clip("bar", H1, SE, '<div class="dot"></div><div class="t">EL TÍO <b>EFRA</b> · OPINIÓN</div>', "card", 4))
v.js(f'tl.fromTo("#bar",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.25}},{H1:.3f});')
v.js(f'tl.fromTo("#vz",{{scale:1.15}},{{scale:1.0,duration:.4,ease:"power3.out"}},{H1:.3f});')

# ROUTE: primero Villavicencio, ahora sur de Bolívar
tV, tB = at("Villavicencio"), at("sur")
TRIB0 = at("soldado") - 0.1
v.el(v.clip("ruta", at("primero") - 0.05, TRIB0, '<div id="r1" class="st"><div class="k">PRIMERO</div><div class="pl">📍 VILLAVICENCIO</div></div><div id="r2" class="st"><div class="k">AHORA</div><div class="pl">📍 SUR DE BOLÍVAR</div></div>', "card", 5))
v.js(f'tl.fromTo("#r1",{{x:-1300}},{{x:0,duration:.25,ease:"power3.out"}},{tV - 0.1:.3f});'); v.sfx("swipe", tV - 0.1)
v.js(f'tl.fromTo("#r2",{{x:-1300}},{{x:0,duration:.25,ease:"power3.out"}},{tB - 0.1:.3f});'); v.sfx("swipe", tB - 0.1)
v.cam(at("Bolívar"), 1.14)

# TRIBUTE (respectful: fade, no whoosh/hit, music dips)
TRIB1 = at("retaliación") - 0.05
v.el(v.clip("trib", TRIB0, TRIB1, '<div id="tbg" class="bgt"></div><div class="box" id="tbox"><div class="mem">EN MEMORIA</div>'
     '<div class="rank">Cabo primero</div><div class="name">José Cristóbal<br>Quemba Benavides</div>'
     '<div class="line"><div style="flex:2;background:#FFD400"></div><div style="flex:1;background:#0038A8"></div><div style="flex:1;background:#E4002B"></div></div>'
     '<div class="conf">Su fallecimiento fue confirmado oficialmente<br>por el Ejército Nacional</div></div>', "card", 6))
v.js(f'tl.fromTo("#tbg",{{opacity:0}},{{opacity:1,duration:.4}},{TRIB0:.3f});tl.fromTo("#tbox",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.6,ease:"power2.out"}},{TRIB0 + 0.15:.3f});')
v.js(f'tl.fromTo("#tbox",{{scale:1}},{{scale:1.04,duration:{TRIB1 - TRIB0:.3f},ease:"none"}},{TRIB0:.3f});')
v.js(f'tl.set("#vz",{{scale:1.0}},{TRIB1:.3f});')
v.cues["calma"] = [TRIB0, TRIB1]

# RETALIACIÓN stamp
v.el(v.clip("ret", TRIB1, S["antemano"][0] - 0.05, '<div id="rtp" class="stamp">RETALIACIÓN</div><div id="rtc" class="chip">AL GOBIERNO ABELARDISTA</div>', "card", 6, 'data-layout-allow-overlap'))
v.js(f'tl.fromTo("#rtp",{{xPercent:-50,scale:3,rotation:-14,opacity:0}},{{xPercent:-50,scale:1,rotation:-6,opacity:1,duration:.2,ease:"power4.in"}},{TRIB1:.3f});'); v.sfx("hit", TRIB1)
v.js(f'tl.fromTo("#ret",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{TRIB1 + 0.2:.3f});')
t = at("gobierno"); v.js(f'tl.fromTo("#rtc",{{xPercent:-50,y:40,opacity:0}},{{xPercent:-50,y:0,opacity:1,duration:.22}},{t - 0.1:.3f});'); v.sfx("pop", t - 0.1)
v.cam(at("abelardista"), 1.12)

# ANTEMANO quote — framing switch at section start (E3)
A0 = S["antemano"][0]
v.js(f'tl.set("#vz",{{scale:1.1}},{A0:.3f});'); v.flash(A0)
v.el(v.clip("ante", at("conocíamos") - 0.05, S["presidente"][0] - 0.05, '<div id="aq" class="q">«LO SABÍAMOS DE ANTEMANO»</div>', "card", 5))
t = at("conocíamos"); v.js(f'tl.fromTo("#aq",{{scale:.5,rotation:-4,opacity:0}},{{scale:1,rotation:-2,opacity:1,duration:.22,ease:"back.out(2)"}},{t - 0.05:.3f});'); v.sfx("pop", t - 0.05)

# CON EL PRESIDENTE — framing back to 1.0
P0 = S["presidente"][0]
v.js(f'tl.set("#vz",{{scale:1.0}},{P0:.3f});'); v.flash(P0)
v.el(v.clip("pres", at("estamos") - 0.05, S["final"][0] - 0.05, '<div id="pk" class="k">ESTAMOS CON</div><div id="pp" class="pp">EL PRESIDENTE</div>', "card", 5))
v.js(f'tl.fromTo("#pk",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.22}},{at("estamos") - 0.05:.3f});'); v.sfx("swipe", at("estamos") - 0.05)
t = at("presidente"); v.js(f'tl.fromTo("#pp",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.in"}},{t - 0.05:.3f});'); v.sfx("hit", t - 0.05)
v.cam(at("consecuencias"), 1.12)

# FUERTE Y PODEROSO — framing switch
F0 = S["final"][0]
v.js(f'tl.set("#vz",{{scale:1.1}},{F0:.3f});'); v.flash(F0)
tf, tp = at("fuerte"), at("poderoso")
X0 = at("que", tp) - 0.05
v.el(v.clip("fuerte", tf - 0.05, X0, '<div id="f1" class="big" style="top:260px">FUERTE</div><div id="f2" class="big" style="top:420px">Y PODEROSO</div>', "card", 5))
v.js(f'tl.fromTo("#f1",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.in"}},{tf - 0.05:.3f});'); v.sfx("hit", tf - 0.05)
v.js(f'tl.fromTo("#f2",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.in"}},{tp - 0.05:.3f});'); v.sfx("thump", tp - 0.05)
v.cam(tp, 1.2)

# CLOSE over the photo (other crop) with ✖ list
v.cutaway("cutX", X0, SE, "p1.jpg", pos="66% 40%", x0=2, x1=-2)
items = [("TERRORISMO", at("terrorismo", X0)), ("NARCOTRÁFICO", at("narcotráfico")), ("DÉCADAS DE VIOLENCIA", at("décadas"))]
rows = "".join(f'<div id="x{k}" class="row"><div class="ic">✖</div>{txt}</div>' for k, (txt, _) in enumerate(items))
v.el(v.clip("xl", X0 + 0.1, SE, f'<div id="xt" class="vt">PARA SALVARNOS DEL…</div>{rows}', "card", 5))
v.js(f'tl.fromTo("#xt",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.2}},{X0 + 0.1:.3f});')
for k, (_, t) in enumerate(items):
    v.js(f'tl.fromTo("#x{k}",{{x:-1300}},{{x:0,duration:.25,ease:"power3.out"}},{t - 0.08:.3f});'); v.sfx("buzz", t - 0.02)
v.sfx("riser", SE - 1.0)

# END CARD
v.el(v.clip("end", SE, v.D, '<div id="eb" class="bgd"></div><div class="box"><div id="e1" class="a">COLOMBIA EN ALERTA</div><div id="e2" class="b">¿Y TÚ QUÉ OPINAS?</div><div id="e3" class="c">COMENTA 👇</div><div id="e4" class="flag"><div style="flex:2;background:#FFD400"></div><div style="flex:1;background:#0038A8"></div><div style="flex:1;background:#E4002B"></div></div><div id="e5" class="cta">SÍGUEME Y COMPARTE</div><div id="e6" class="s">El Tío Efra</div></div>', "card", 7))
v.js(f'tl.fromTo("#eb",{{opacity:0}},{{opacity:1,duration:.25}},{SE:.3f});')
v.js(f'["#e1","#e2","#e3","#e4","#e5","#e6"].forEach((s,i)=>tl.fromTo(s,{{y:60,opacity:0}},{{y:0,opacity:1,duration:.28,ease:"power3.out"}},{SE + 0.08:.3f}+i*.12));')
v.js(f'tl.fromTo("#e5",{{scale:1}},{{scale:1.07,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{SE + 1.0:.3f});')
v.sfx("hit", SE); v.sfx("pop", SE + 0.6)
v.write(build_t=S["presidente"][0])
