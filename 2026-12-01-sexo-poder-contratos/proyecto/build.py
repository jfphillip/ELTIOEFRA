"""Sexo, poder y contratos — Casa de Nariño (2026-12-01). Built on herramientas/hf_base.py; images from Wikimedia Commons."""
import sys
sys.path.insert(0, "/home/user/ELTIOEFRA/herramientas")
from hf_base import Video
W = sys.argv[1]
CSS = '''
#hook{left:70px;right:130px;top:250px}
#hook .kick{display:inline-block;background:#E4002B;color:#fff;font:900 40px "IDB";letter-spacing:.06em;padding:10px 22px;border-radius:8px}
#hook .bw{color:#fff;font:900 128px/0.98 "IDB";white-space:nowrap;-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6);margin-top:10px}
#hook .bw.y{color:#FFD400}
#bar{left:70px;top:150px}
.lab{left:70px;top:1120px}
#plate{left:70px;top:250px}
#plate .k{display:inline-block;background:#E4002B;color:#fff;font:900 40px "IDB";letter-spacing:.06em;padding:10px 22px;border-radius:10px}
#plate .n{margin-top:12px;background:#FFD400;color:#0b1430;font:900 70px/1 "IDB";padding:16px 28px 12px;border-radius:12px;display:inline-block}
#plate .r{display:block;width:max-content;background:rgba(6,12,32,.92);color:#fff;font:700 38px "IB";padding:12px 24px;border-radius:0 0 12px 12px}
#inv{left:70px;right:130px;top:250px;text-align:center}
#rec{left:70px;top:250px}
#rec .r{display:inline-flex;align-items:center;gap:16px;background:rgba(6,12,32,.9);color:#fff;font:900 56px "IDB";padding:14px 28px;border-radius:14px}
#rec .dot{width:34px;height:34px;border-radius:50%;background:#E4002B;box-shadow:0 0 18px #E4002B}
#len{left:0;right:0;top:0;bottom:0}
#len .stamp{top:300px;font-size:100px}
'''
v = Video(W, fixes={"sexto": "Sexo", "contrato,": "contratos,", "lenosidio": "lenocinio", "fiscalía,": "Fiscalía,", "casa": "Casa"}, extra_css=CSS)
SE, at = v.speech_end, v.at
t_sexo, t_poder, t_contr = at("Sexo"), at("poder"), at("contratos")
t_en1, t_gob, t_aqui = at("en"), at("gobierno"), at("aquí")
t_ante, t_pers, t_grab, t_en2 = at("ante"), at("personas"), at("grabaciones"), at("en", at("grabaciones"))
t_nar2, t_len = at("Nariño", t_en2), at("lenocinio")

# HOOK: night palace + SEXO / PODER / CONTRATOS slamming on each word
v.el(v.clip("cutH", 0.0, t_en1, '<img id="imcutH" src="assets/img/noche.jpg" style="object-position:50% 50%"><div class="shade"></div>', "cut", 2))
v.js(f'cut("#cutH","#imcutH",0,{t_en1:.3f},0,-3);')
v.el(v.clip("hook", 0.0, t_en1, '<div id="hk0" class="kick">● ESCÁNDALO</div><div id="hw1" class="bw">SEXO,</div><div id="hw2" class="bw">PODER</div><div id="hw3" class="bw y">Y CONTRATOS</div>', "card", 4))
v.js('tl.fromTo("#hk0",{x:-300,opacity:0},{x:0,opacity:1,duration:.18,ease:"power3.out"},0);')
for k, t in ((1, t_sexo), (2, t_poder), (3, t_contr)):
    v.js(f'tl.fromTo("#hw{k}",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.18,ease:"power4.in"}},{max(t - 0.06, 0):.3f});')
    v.js(f'tl.fromTo("#hook",{{x:0}},{{x:10,duration:.03,yoyo:true,repeat:3,ease:"none"}},{t + 0.12:.3f});')
    v.sfx("hit" if k != 2 else "thump", max(t - 0.02, 0))
# interior: "en eso se convirtió la Casa de Nariño"
v.cutaway("cutI", t_en1, t_gob - 0.1, "hall.jpg", pos="50% 50%", x0=-2, x1=2)
v.el(v.clip("labI", t_en1 + 0.1, t_gob - 0.1, '<div id="laI" class="p">Casa de Nariño</div>', "card lab", 5))
v.js(f'tl.fromTo("#laI",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{t_en1 + 0.1:.3f});'); v.sfx("pop", t_en1 + 0.1)
# Petro
v.cutaway("cutP", t_gob - 0.1, t_aqui - 0.05, "petro.jpg", pos="32% 40%", x0=0, x1=2)
v.el(v.clip("labP", t_gob, t_aqui - 0.05, '<div id="laP" class="p">Gobierno de Gustavo Petro</div>', "card lab", 5))
v.js(f'tl.fromTo("#laP",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{t_gob:.3f});'); v.sfx("pop", t_gob)
# bar from the first return to the face
v.el(v.clip("bar", t_aqui - 0.05, SE, '<div class="dot"></div><div class="t">EL TÍO <b>EFRA</b> · OPINIÓN</div>', "card", 4))
v.js(f'tl.fromTo("#bar",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.25}},{t_aqui - 0.05:.3f});')
v.js(f'tl.fromTo("#vz",{{scale:1.15}},{{scale:1.0,duration:.4,ease:"power3.out"}},{t_aqui - 0.05:.3f});')
# revelaciones (on face)
t_rev, t_dai = at("revelaciones"), at("Daisy")
v.el(v.clip("plate", t_rev - 0.05, t_ante - 0.1, '<div id="pl0" class="k">● IMPACTANTES REVELACIONES</div><br><div id="pl1" class="n">DAISY RODRÍGUEZ</div>', "card", 5))
v.js(f'tl.fromTo("#pl0",{{x:-700}},{{x:0,duration:.25,ease:"power3.out"}},{t_rev - 0.05:.3f});'); v.sfx("swipe", t_rev - 0.05)
v.js(f'tl.fromTo("#pl1",{{x:-900}},{{x:0,duration:.25,ease:"power3.out"}},{t_dai - 0.05:.3f});'); v.sfx("swipe", t_dai - 0.05)
v.cam(at("impactantes"), 1.12)
# Fiscalía
v.cutaway("cutF", t_ante - 0.1, t_pers - 0.05, "fiscalia.jpg", pos="30% 50%", x0=0, x1=-3)
v.el(v.clip("labF", t_ante, t_pers - 0.05, '<div id="laF" class="p">Ante la Fiscalía</div>', "card lab", 5))
v.js(f'tl.fromTo("#laF",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{t_ante:.3f});'); v.sfx("pop", t_ante)
# personas involucradas (face) — framing switch
v.js(f'tl.set("#vz",{{scale:1.1}},{t_pers - 0.05:.3f});')
v.el(v.clip("inv", t_pers - 0.05, t_grab - 0.1, '<div id="iq" class="q">PERSONAS INVOLUCRADAS</div>', "card", 5))
v.js(f'tl.fromTo("#iq",{{scale:.5,rotation:-4,opacity:0}},{{scale:1,rotation:-2,opacity:1,duration:.22,ease:"back.out(2)"}},{t_pers - 0.05:.3f});'); v.sfx("pop", t_pers - 0.05)
# grabaciones
v.cutaway("cutG", t_grab - 0.1, t_en2 - 0.05, "grabadora.jpg", pos="50% 50%", x0=0, x1=0)
v.el(v.clip("rec", t_grab - 0.05, t_en2 - 0.05, '<div class="r"><div class="dot" id="rd"></div>GRABACIONES</div>', "card", 5))
v.js(f'tl.fromTo("#rec",{{x:-700}},{{x:0,duration:.22,ease:"power3.out"}},{t_grab - 0.05:.3f});tl.fromTo("#rd",{{opacity:1}},{{opacity:.15,duration:.25,yoyo:true,repeat:3,ease:"none"}},{t_grab + 0.2:.3f});')
v.sfx("buzz", t_grab)
# close on the face: back to 1.0, punch on Nariño, LENOCINIO PURO stamp
v.js(f'tl.set("#vz",{{scale:1.0}},{t_en2 - 0.05:.3f});')
v.cam(t_nar2, 1.14)
v.el(v.clip("len", t_len - 0.05, SE, '<div id="lp" class="stamp">«LENOCINIO PURO»</div>', "card", 6))
v.js(f'tl.fromTo("#lp",{{xPercent:-50,scale:3,rotation:-14,opacity:0}},{{xPercent:-50,scale:1,rotation:-6,opacity:1,duration:.2,ease:"power4.in"}},{t_len - 0.05:.3f});'); v.sfx("hit", t_len - 0.05)
v.js(f'tl.fromTo("#len",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{t_len + 0.15:.3f});')
v.cam(t_len, 1.24)
v.sfx("riser", t_len - 1.0)
# END
v.el(v.clip("end", SE, v.D, '<div id="eb" class="bgd"></div><div class="box"><div id="e1" class="a">SEXO, PODER Y CONTRATOS</div><div id="e2" class="b">¿Y TÚ QUÉ OPINAS?</div><div id="e3" class="c">COMENTA 👇</div><div id="e4" class="flag"><div style="flex:2;background:#FFD400"></div><div style="flex:1;background:#0038A8"></div><div style="flex:1;background:#E4002B"></div></div><div id="e5" class="cta">SÍGUEME Y COMPARTE</div><div id="e6" class="s">El Tío Efra</div></div>', "card", 7))
v.js(f'tl.fromTo("#eb",{{opacity:0}},{{opacity:1,duration:.25}},{SE:.3f});')
v.js(f'["#e1","#e2","#e3","#e4","#e5","#e6"].forEach((s,i)=>tl.fromTo(s,{{y:60,opacity:0}},{{y:0,opacity:1,duration:.28,ease:"power3.out"}},{SE + 0.08:.3f}+i*.12));')
v.js(f'tl.fromTo("#e5",{{scale:1}},{{scale:1.07,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{SE + 1.0:.3f});')
v.sfx("hit", SE); v.sfx("pop", SE + 0.6)
v.write(build_t=t_aqui, no_caps=[(0.0, t_en1)])
