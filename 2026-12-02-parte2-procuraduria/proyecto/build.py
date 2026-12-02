"""Sexo, poder y contratos · Parte 2 — la Procuraduría inspecciona la Presidencia (2026-12-02). hf_base + Wikimedia Commons."""
import sys
sys.path.insert(0, "/home/user/ELTIOEFRA/herramientas")
from hf_base import Video
W = sys.argv[1]
CSS = '''
#hook{left:70px;right:130px;top:250px}
#hook .kick{display:inline-block;background:#E4002B;color:#fff;font:900 40px "IDB";letter-spacing:.06em;padding:10px 22px;border-radius:8px}
#hook .bw{color:#fff;font:900 128px/0.98 "IDB";-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6);margin-top:10px;white-space:nowrap}
#hook .bw.y{color:#FFD400}
#bar{left:70px;top:150px}
.lab{left:70px;top:1120px}
#insp{left:0;right:0;top:0;bottom:0}
#insp .stamp{top:300px;font-size:86px}
#insp .chip{position:absolute;left:50%;top:450px;background:#FFD400;color:#0b1430;font:900 52px "IDB";padding:12px 26px;border-radius:12px;white-space:nowrap}
#din{left:0;right:0;top:0;bottom:0}
#din .qw{position:absolute;left:70px;right:130px;top:250px;text-align:center;z-index:2}
#din .bill{position:absolute;width:190px;height:92px;border-radius:10px;background:linear-gradient(135deg,#2f7d4f,#1b5e3a);border:4px solid #a7d9b6;box-shadow:0 10px 30px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;color:#d9f5e2;font:900 46px "IDB"}
#rel{left:70px;right:130px;top:250px}
#rel .pill{display:inline-block;background:rgba(6,12,32,.92);color:#fff;font:900 56px "IDB";padding:14px 26px;border-radius:14px;border-left:10px solid #FFD400;margin-bottom:14px}
#rel .pill.r{border-left-color:#E4002B;color:#FFD400}
#xl{left:70px;right:130px;top:250px}
#xl .row{display:flex;align-items:center;gap:20px;background:rgba(6,12,32,.9);border-radius:14px;padding:14px 24px;margin-bottom:12px;color:#fff;font:900 60px "IDB"}
#xl .ic{width:66px;height:66px;border-radius:50%;background:#E4002B;display:flex;align-items:center;justify-content:center;font:900 42px "IDB";flex:none}
#xl .vt{color:#FFD400;font:900 40px "IDB";letter-spacing:.1em;margin-bottom:12px;text-shadow:0 3px 10px #000}
#interr{left:70px;right:130px;top:250px;text-align:center}
#mec{left:70px;right:130px;top:250px;text-align:center}
#dev{left:70px;right:130px;top:250px}
#dev .row{display:flex;align-items:center;gap:20px;background:rgba(6,12,32,.9);border-radius:14px;padding:14px 24px;margin-bottom:12px;color:#fff;font:900 58px "IDB"}
#dev .ic{width:66px;height:66px;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 42px "IDB";flex:none}
#car{left:0;right:0;top:0;bottom:0}
#car .stamp{top:300px;font-size:120px}
#rec{left:0;right:0;top:0;bottom:0}
#rec .big{position:absolute;left:70px;right:130px;text-align:center;color:#FFD400;font:900 92px/1.02 "IDB";-webkit-text-stroke:3px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6)}
'''
v = Video(W, fixes={"Setzo,": "Sexo,", "contrato,": "contratos,", "impestionar": "inspeccionar", "presidencia.": "Presidencia."}, extra_css=CSS)
S, SE, at = v.secs, v.speech_end, v.at
def pop(id_, t, sfx="pop"):
    v.js(f'tl.fromTo("#{id_}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{t:.3f});'); v.sfx(sfx, t)
def slide(id_, t, sfx="swipe", frm=-1300):
    v.js(f'tl.fromTo("#{id_}",{{x:{frm}}},{{x:0,duration:.25,ease:"power3.out"}},{t:.3f});'); v.sfx(sfx, t)
def stamp(id_, t, rot=-6):
    v.js(f'tl.fromTo("#{id_}",{{xPercent:-50,scale:3,rotation:{rot * 2},opacity:0}},{{xPercent:-50,scale:1,rotation:{rot},opacity:1,duration:.2,ease:"power4.in"}},{t:.3f});'); v.sfx("hit", t)

# HOOK: palace at night (series continuity) — SEXO, / PODER / Y CONTRATOS + PARTE 2
t_sexo, t_poder, t_contr, t_procu = at("Sexo"), at("poder"), at("contratos"), at("Procuraduría")
v.el(v.clip("cutH", 0.0, t_procu - 0.05, '<img id="imcutH" src="assets/img/noche.jpg" style="object-position:50% 50%"><div class="shade"></div>', "cut", 2))
v.js(f'cut("#cutH","#imcutH",0,{t_procu:.3f},0,-3);')
v.el(v.clip("hook", 0.0, t_procu - 0.05, '<div id="hk0" class="kick">● PARTE 2</div><div id="hw1" class="bw">SEXO,</div><div id="hw2" class="bw">PODER</div><div id="hw3" class="bw y">Y CONTRATOS</div>', "card", 4))
v.js('tl.fromTo("#hk0",{x:-300,opacity:0},{x:0,opacity:1,duration:.18,ease:"power3.out"},0);')
for k, t in ((1, t_sexo), (2, t_poder), (3, t_contr)):
    v.js(f'tl.fromTo("#hw{k}",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.18,ease:"power4.in"}},{max(t - 0.06, 0):.3f});')
    v.js(f'tl.fromTo("#hook",{{x:0}},{{x:10,duration:.03,yoyo:true,repeat:3,ease:"none"}},{t + 0.12:.3f});')
    v.sfx("hit" if k != 2 else "thump", max(t - 0.02, 0))
# Procuraduría tower → interior with INSPECCIÓN stamp
t_ins = at("inspeccionar")
v.cutaway("cutP", t_procu - 0.05, t_ins - 0.05, "procu.jpg", pos="50% 30%", x0=0, x1=0)
v.el(v.clip("labP", t_procu, t_ins - 0.05, '<div id="laP" class="p">Procuraduría</div>', "card lab", 5)); pop("laP", t_procu)
v.cutaway("cutI", t_ins - 0.05, S["dinero"][0], "interior.jpg", pos="45% 50%", x0=-2, x1=2)
v.el(v.clip("insp", t_ins - 0.05, S["dinero"][0], '<div id="isp" class="stamp">INSPECCIÓN</div><div id="isc" class="chip">A LA PRESIDENCIA</div>', "card", 6, 'data-layout-allow-overlap'))
stamp("isp", t_ins - 0.05)
t_pres = at("Presidencia"); v.js(f'tl.fromTo("#isc",{{xPercent:-50,y:40,opacity:0}},{{xPercent:-50,y:0,opacity:1,duration:.22}},{t_pres - 0.1:.3f});'); v.sfx("pop", t_pres - 0.1)
# bar
D0 = S["dinero"][0]
v.el(v.clip("bar", D0, SE, '<div class="dot"></div><div class="t">EL TÍO <b>EFRA</b> · OPINIÓN</div>', "card", 4))
v.js(f'tl.fromTo("#bar",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.25}},{D0:.3f});tl.fromTo("#vz",{{scale:1.15}},{{scale:1.0,duration:.4,ease:"power3.out"}},{D0:.3f});')
# DINERO: question + falling bills
t_din = at("dinero")
bills = "".join(f'<div class="bill" id="b{k}" style="left:{60 + (k * 173) % 800}px;top:0px">$</div>' for k in range(10))
v.el(v.clip("din", D0, S["relaciones"][0] - 0.05, f'<div class="qw"><div class="q" id="dq">¿QUÉ PASÓ CON EL DINERO?</div></div>{bills}', "card", 5, 'data-layout-allow-overlap'))
v.js(f'tl.fromTo("#dq",{{scale:.5,rotation:-4,opacity:0}},{{scale:1,rotation:-2,opacity:1,duration:.22,ease:"back.out(2)"}},{D0 + 0.05:.3f});'); v.sfx("pop", D0 + 0.05)
for k in range(10):   # bills rain through the frame and leave (never parked over the face or the question)
    v.js(f'tl.fromTo("#b{k}",{{y:-200,rotation:{(-1) ** k * 30}}},{{y:2100,rotation:{(-1) ** k * -20},duration:1.1,ease:"power1.in"}},{t_din - 0.2 + k * 0.12:.3f});')
v.sfx("whoosh", t_din)
# RELACIONES → VÍCTIMAS → ✖ list (framing switches to break the 9.7 s on the face)
R0 = S["relaciones"][0]
v.js(f'tl.set("#vz",{{scale:1.1}},{R0:.3f});'); v.flash(R0)
t_rel, t_pol, t_vic = at("relaciones"), at("políticamente"), at("víctimas")
v.el(v.clip("rel", t_rel - 0.05, at("en", t_vic) - 0.1, '<div id="rp1" class="pill">RELACIONES POLÍTICAS</div><br><div id="rp2" class="pill r">PARA ATRAER VÍCTIMAS</div>', "card", 5))
slide("rp1", t_pol - 0.1); slide("rp2", t_vic - 0.1)
X0 = at("en", t_vic) - 0.05
v.js(f'tl.set("#vz",{{scale:1.0}},{X0:.3f});'); v.flash(X0)
items = [("PROSTITUCIÓN", at("prostitución")), ("DROGA", at("droga")), ("ALCOHOL", at("alcohol"))]
rows = "".join(f'<div id="x{k}" class="row"><div class="ic">✖</div>{txt}</div>' for k, (txt, _) in enumerate(items))
v.el(v.clip("xl", X0, S["petro"][0] - 0.05, f'<div id="xt" class="vt">EL VICIO DE LA…</div>{rows}', "card", 5))
v.js(f'tl.fromTo("#xt",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.2}},{X0:.3f});')
for k, (_, t) in enumerate(items):
    slide(f"x{k}", t - 0.08, "buzz")
# PETRO tendrá que responder
P0 = S["petro"][0]; t_int = at("interrogantes")
v.cutaway("cutPe", P0 - 0.05, t_int - 0.15, "petro.jpg", pos="32% 40%", x0=0, x1=2)
v.el(v.clip("labPe", P0, t_int - 0.15, '<div id="laPe" class="p">Petro tendrá que responder</div>', "card lab", 5)); pop("laPe", P0 + 0.05)
v.el(v.clip("interr", t_int - 0.15, S["plata"][0] - 0.05, '<div id="iq" class="q">¿MUCHOS INTERROGANTES?</div>', "card", 5)); pop("iq", t_int - 0.15)
v.cam(t_int, 1.12)
# MECATEADO — framing switch + quote
M0 = S["plata"][0]
v.js(f'tl.set("#vz",{{scale:1.1}},{M0:.3f});'); v.flash(M0)
t_mec = at("mecateado")
v.el(v.clip("mec", t_mec - 0.1, S["carcel"][0] - 0.05, '<div id="mq" class="q">«SE MECATEÓ LA PLATA EN COSITAS»</div>', "card", 5)); pop("mq", t_mec - 0.1)
v.cam(at("cositas"), 1.2)
# DEVOLVERLA ✔ / si no → CÁRCEL
C0 = S["carcel"][0]; t_dev, t_carc = at("devolverla"), at("cárcel")
v.js(f'tl.set("#vz",{{scale:1.0}},{C0:.3f});'); v.flash(C0)
v.el(v.clip("dev", t_dev - 0.1, t_carc - 0.15, '<div id="d1" class="row"><div class="ic" style="background:#18B45B">✔</div>DEVOLVER LA PLATA</div><div id="d2" class="row"><div class="ic" style="background:#E4002B">✖</div>O PAGAR CON…</div>', "card", 5))
slide("d1", t_dev - 0.1); slide("d2", at("si", t_dev) - 0.05)
v.cutaway("cutC", t_carc - 0.15, at("porque", t_carc) - 0.05, "carcel.jpg", pos="50% 50%", x0=0, x1=0)
v.el(v.clip("car", t_carc - 0.15, at("porque", t_carc) - 0.05, '<div id="cs" class="stamp">CÁRCEL</div>', "card", 6)); stamp("cs", t_carc - 0.12)
v.js(f'tl.fromTo("#car",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{t_carc + 0.1:.3f});')
# LOS RECURSOS PÚBLICOS SE RESPETAN
R1 = at("porque", t_carc) - 0.05; t_recu, t_resp = at("recursos"), at("respetan")
v.el(v.clip("rec", t_recu - 0.1, SE, '<div id="r1" class="big" style="top:250px">LOS RECURSOS PÚBLICOS</div><div id="r2" class="big" style="top:450px;color:#fff">SE RESPETAN</div>', "card", 5))
v.js(f'tl.fromTo("#r1",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.2,ease:"power4.in"}},{t_recu - 0.1:.3f});'); v.sfx("thump", t_recu - 0.1)
v.js(f'tl.fromTo("#r2",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.2,ease:"power4.in"}},{t_resp - 0.1:.3f});'); v.sfx("hit", t_resp - 0.1)
v.cam(t_resp, 1.22)
v.sfx("riser", SE - 1.0)
# END
v.el(v.clip("end", SE, v.D, '<div id="eb" class="bgd"></div><div class="box"><div id="e1" class="a">SEXO, PODER Y CONTRATOS · PARTE 2</div><div id="e2" class="b">¿Y TÚ QUÉ OPINAS?</div><div id="e3" class="c">COMENTA 👇</div><div id="e4" class="flag"><div style="flex:2;background:#FFD400"></div><div style="flex:1;background:#0038A8"></div><div style="flex:1;background:#E4002B"></div></div><div id="e5" class="cta">SÍGUEME Y COMPARTE</div><div id="e6" class="s">El Tío Efra</div></div>', "card", 7))
v.js(f'tl.fromTo("#eb",{{opacity:0}},{{opacity:1,duration:.25}},{SE:.3f});')
v.js(f'["#e1","#e2","#e3","#e4","#e5","#e6"].forEach((s,i)=>tl.fromTo(s,{{y:60,opacity:0}},{{y:0,opacity:1,duration:.28,ease:"power3.out"}},{SE + 0.08:.3f}+i*.12));')
v.js(f'tl.fromTo("#e5",{{scale:1}},{{scale:1.07,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{SE + 1.0:.3f});')
v.sfx("hit", SE); v.sfx("pop", SE + 0.6)
v.write(build_t=S["relaciones"][0], no_caps=[(0.0, t_procu - 0.05)])
