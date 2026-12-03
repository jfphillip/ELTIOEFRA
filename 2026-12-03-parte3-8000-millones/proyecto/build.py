"""Sexo, poder y contratos · Parte 3 — 8.000 millones (2026-12-03). hf_base + Wikimedia Commons."""
import sys
sys.path.insert(0, "/home/user/ELTIOEFRA/herramientas")
from hf_base import Video
W = sys.argv[1]
CSS = '''
#hook{left:70px;right:130px;top:250px}
#hook .kick{display:inline-block;background:#E4002B;color:#fff;font:900 40px "IDB";letter-spacing:.06em;padding:10px 22px;border-radius:8px}
#hook .num{color:#FFD400;font:900 118px/1 "IDB";-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6);margin-top:14px;white-space:nowrap;font-variant-numeric:tabular-nums}
#hook .sub{color:#fff;font:900 70px "IDB";-webkit-text-stroke:3px #0b1430;paint-order:stroke fill;margin-top:4px}
#hook .chip{display:inline-block;margin-top:18px;background:rgba(6,12,32,.92);color:#fff;font:800 44px "IDX";padding:12px 24px;border-radius:12px}
#gus{left:0;right:0;top:0;bottom:0}
#gus .stamp{top:1030px;font-size:84px}
#bar{left:70px;top:150px}
.lab{left:70px;top:1120px}
#cp,#gq,#alq,#nq{left:70px;right:130px;top:250px;text-align:center}
#serie{left:70px;right:130px;top:250px}
#serie .k{display:inline-block;background:rgba(6,12,32,.92);color:#fff;font:900 40px "IDB";letter-spacing:.08em;padding:10px 22px;border-radius:10px}
#serie .t{color:#FFD400;font:900 86px/1 "IDB";-webkit-text-stroke:3px #0b1430;paint-order:stroke fill;text-shadow:0 8px 24px rgba(0,0,0,.5);margin-top:10px}
#serie .p{display:inline-block;margin-top:12px;background:#E4002B;color:#fff;font:900 44px "IDB";padding:8px 20px;border-radius:10px}
#esc{left:0;right:0;top:0;bottom:0}
#esc .stamp{top:300px;font-size:96px}
#lst{left:70px;right:130px;top:250px}
#lst .row{display:flex;align-items:center;gap:20px;background:rgba(6,12,32,.9);border-radius:14px;padding:14px 24px;margin-bottom:12px;color:#fff;font:900 60px "IDB"}
#lst .ic{width:66px;height:66px;border-radius:50%;background:#E4002B;display:flex;align-items:center;justify-content:center;font:900 42px "IDB";flex:none}
#lst .vt{color:#FFD400;font:900 40px "IDB";letter-spacing:.1em;margin-bottom:12px;text-shadow:0 3px 10px #000}
#tri{left:0;right:0;top:0;bottom:0}
#tri .big{position:absolute;left:70px;right:130px;text-align:center;color:#fff;font:900 84px/1 "IDB";-webkit-text-stroke:3px #0b1430;paint-order:stroke fill;text-shadow:0 8px 24px rgba(0,0,0,.6);white-space:nowrap}
#tri .big.y{color:#FFD400}
#uri .note{margin-top:10px;color:#fff;font:600 30px "IS";text-shadow:0 2px 8px #000}
'''
v = Video(W, fixes={"petro": "Petro", "guajira": "Guajira", "contrato,": "contratos,", "mil": "mil"}, extra_css=CSS)
S, SE, at = v.secs, v.speech_end, v.at
def pop(id_, t, sfx="pop"):
    v.js(f'tl.fromTo("#{id_}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{t:.3f});'); v.sfx(sfx, t)
def slide(id_, t, sfx="swipe"):
    v.js(f'tl.fromTo("#{id_}",{{x:-1300}},{{x:0,duration:.25,ease:"power3.out"}},{t:.3f});'); v.sfx(sfx, t)
def stamp(id_, t, rot=-6):
    v.js(f'tl.fromTo("#{id_}",{{xPercent:-50,scale:3,rotation:{rot * 2},opacity:0}},{{xPercent:-50,scale:1,rotation:{rot},opacity:1,duration:.2,ease:"power4.in"}},{t:.3f});'); v.sfx("hit", t)

# HOOK: $8.000.000.000 count-up over the palace at night (series continuity)
H1 = S["pregunta"][0]; t_mill, t_pres, t_gus = at("millones"), at("presupuesto"), at("gusticos")
v.el(v.clip("cutH", 0.0, H1, '<img id="imcutH" src="assets/img/noche.jpg" style="object-position:50% 50%"><div class="shade"></div>', "cut", 2))
v.js(f'cut("#cutH","#imcutH",0,{H1:.3f},0,-3);')
v.el(v.clip("hook", 0.0, H1, '<div id="hk0" class="kick">● PARTE 3</div><div id="num" class="num">$0</div><div id="hs" class="sub">DE PESOS</div><div id="hc" class="chip">DE NUESTRO PRESUPUESTO</div>', "card", 4))
v.js('tl.fromTo("#hk0",{x:-300,opacity:0},{x:0,opacity:1,duration:.18,ease:"power3.out"},0);')
v.js(f'''const cnt={{n:0}};const fmt=n=>"$"+Math.round(n).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,".");
tl.fromTo(cnt,{{n:0}},{{n:8000000000,duration:{t_mill + 0.3:.3f},ease:"power2.out",onUpdate:()=>{{document.getElementById("num").textContent=fmt(cnt.n);}}}},0);
tl.fromTo("#num",{{scale:1.5}},{{scale:1,duration:.3,ease:"power3.out"}},0);''')
v.sfx("riser", 0.0); v.sfx("hit", t_mill + 0.3)
v.js(f'tl.fromTo("#hook",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{t_mill + 0.3:.3f});')
v.js(f'tl.fromTo("#hs",{{y:30,opacity:0}},{{y:0,opacity:1,duration:.2}},{at("pesos") - 0.05:.3f});'); v.sfx("swipe", at("pesos") - 0.05)
v.js(f'tl.fromTo("#hc",{{x:-900}},{{x:0,duration:.25,ease:"power3.out"}},{t_pres - 0.1:.3f});'); v.sfx("swipe", t_pres - 0.1)
v.el(v.clip("gus", t_gus - 0.1, H1, '<div id="gs" class="stamp">«PARA SUS GUSTICOS»</div>', "card", 6)); stamp("gs", t_gus - 0.1)
# ¿Cómo les parece?
v.el(v.clip("bar", H1, SE, '<div class="dot"></div><div class="t">EL TÍO <b>EFRA</b> · OPINIÓN</div>', "card", 4))
v.js(f'tl.fromTo("#bar",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.25}},{H1:.3f});tl.fromTo("#vz",{{scale:1.15}},{{scale:1.0,duration:.4,ease:"power3.out"}},{H1:.3f});')
v.flash(H1)
v.el(v.clip("cp", H1 + 0.02, S["serie"][0] - 0.05, '<div id="cpq" class="q">¿CÓMO LES PARECE?</div>', "card", 5)); pop("cpq", H1 + 0.02)
v.cam(at("parece"), 1.14)
# Series card
SR = S["serie"][0]; t_sx = at("sexo")
v.js(f'tl.set("#vz",{{scale:1.0}},{SR:.3f});')
v.el(v.clip("serie", at("noticia") - 0.1, S["escrupulos"][0] - 0.05, '<div id="sk" class="k">LA NOTICIA DE</div><div id="st" class="t">SEXO, PODER<br>Y CONTRATOS</div><div id="sp" class="p">PARTE 3</div>', "card", 5))
slide("sk", at("noticia") - 0.1); pop("st", t_sx - 0.05, "thump"); pop("sp", at("contratos") + 0.1)
# Sin escrúpulos — framing switch
E0 = S["escrupulos"][0]
v.js(f'tl.set("#vz",{{scale:1.1}},{E0:.3f});'); v.flash(E0)
t_esc = at("escrúpulos")
v.el(v.clip("esc", at("ningún") - 0.05, S["guajira"][0] - 0.05, '<div id="es" class="stamp">SIN ESCRÚPULOS</div>', "card", 6)); stamp("es", at("ningún") - 0.05)
v.js(f'tl.fromTo("#esc",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{t_esc:.3f});')
# La Guajira
G0 = S["guajira"][0]
v.cutaway("cutG", G0 - 0.05, S["gustos"][0] - 0.05, "guajira.jpg", pos="50% 50%", x0=0, x1=0)
v.el(v.clip("labG", at("Guajira") - 0.1, S["gustos"][0] - 0.05, '<div id="laG" class="p">La Guajira</div>', "card lab", 5)); pop("laG", at("Guajira") - 0.1)
v.el(v.clip("gq", G0, S["gustos"][0] - 0.05, '<div id="gqq" class="q">¿CUÁNTOS NIÑOS HUBIÉRAMOS ALIMENTADO?</div>', "card", 5)); pop("gqq", G0 + 0.05)
# Sus gustos / sus antojos (face)
U0 = S["gustos"][0]; t_pr = at("presidente", U0)
v.js(f'tl.set("#vz",{{scale:1.0}},{U0:.3f});')
v.el(v.clip("lst", at("gustos") - 0.1, t_pr - 0.35, '<div id="lv" class="vt">NO LE IMPORTÓ… SINO</div><div id="l1" class="row"><div class="ic">✖</div>SUS GUSTOS</div><div id="l2" class="row"><div class="ic">✖</div>SUS ANTOJOS</div>', "card", 5))
v.js(f'tl.fromTo("#lv",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.2}},{at("gustos") - 0.1:.3f});')
slide("l1", at("gustos") - 0.08, "buzz"); slide("l2", at("antojos") - 0.08, "buzz")
# Palace: un cargo de dignidad
P0 = t_pr - 0.35
v.cutaway("cutP", P0, S["importa"][0] - 0.05, "palacio.jpg", pos="50% 50%", x0=-2, x1=2)
v.el(v.clip("labP", at("cargo") - 0.1, S["importa"][0] - 0.05, '<div id="laP" class="p">Un cargo de dignidad</div>', "card lab", 5)); pop("laP", at("cargo") - 0.1)
# Triad on the face (captions hidden: the big words say it)
I0 = S["importa"][0]
v.js(f'tl.set("#vz",{{scale:1.1}},{I0:.3f});')
t1, t2, t3 = at("importa"), at("importó", I0), at("importar")
v.el(v.clip("tri", t1 - 0.25, S["alcaldia"][0] - 0.05, '<div id="t1" class="big" style="top:260px">NO LE IMPORTA</div><div id="t2" class="big" style="top:370px">NI LE IMPORTÓ</div><div id="t3" class="big y" style="top:480px">NI LE VA A IMPORTAR</div>', "card", 5))
for k, t in ((1, t1), (2, t2), (3, t3)):
    v.js(f'tl.fromTo("#t{k}",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.18,ease:"power4.in"}},{t - 0.2:.3f});'); v.sfx("thump" if k < 3 else "hit", t - 0.2)
v.cam(t3, 1.2)
# Alcaldía
A0 = S["alcaldia"][0]
v.cutaway("cutA", A0 - 0.05, S["uribe"][0] - 0.05, "lievano.jpg", pos="35% 50%", x0=0, x1=-3)
v.el(v.clip("alq", A0, S["uribe"][0] - 0.05, '<div id="aq" class="q">¿Y AHORA QUIERE LA ALCALDÍA?</div>', "card", 5)); pop("aq", A0 + 0.02)
# Petro + Uribe (official photo of their Nov 2023 meeting — labelled as such)
R0 = S["uribe"][0]
v.cutaway("cutU", R0 - 0.05, SE, "uribe.jpg", pos="55% 50%", x0=0, x1=2)
v.el(v.clip("uri", at("Uribe") - 0.1, SE, '<div id="laU" class="p" style="font-size:62px">Reunión Petro–Uribe</div><div class="note">Casa de Nariño, nov. 2023 · Foto: Presidencia</div>', "card lab", 5, 'style="top:1060px"')); pop("laU", at("Uribe") - 0.1)
v.el(v.clip("nq", at("nombrar") - 0.1, SE, '<div id="nqq" class="q">¿PARA NOMBRAR AL NUEVO ALCALDE?</div>', "card", 5)); pop("nqq", at("nombrar") - 0.1)
v.sfx("riser", SE - 1.0)
# END
v.el(v.clip("end", SE, v.D, '<div id="eb" class="bgd"></div><div class="box"><div id="e1" class="a">SEXO, PODER Y CONTRATOS · PARTE 3</div><div id="e2" class="b">¿Y TÚ QUÉ OPINAS?</div><div id="e3" class="c">COMENTA 👇</div><div id="e4" class="flag"><div style="flex:2;background:#FFD400"></div><div style="flex:1;background:#0038A8"></div><div style="flex:1;background:#E4002B"></div></div><div id="e5" class="cta">SÍGUEME Y COMPARTE</div><div id="e6" class="s">El Tío Efra</div></div>', "card", 7))
v.js(f'tl.fromTo("#eb",{{opacity:0}},{{opacity:1,duration:.25}},{SE:.3f});')
v.js(f'["#e1","#e2","#e3","#e4","#e5","#e6"].forEach((s,i)=>tl.fromTo(s,{{y:60,opacity:0}},{{y:0,opacity:1,duration:.28,ease:"power3.out"}},{SE + 0.08:.3f}+i*.12));')
v.js(f'tl.fromTo("#e5",{{scale:1}},{{scale:1.07,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{SE + 1.0:.3f});')
v.sfx("hit", SE); v.sfx("pop", SE + 0.6)
v.write(build_t=S["gustos"][0], no_caps=[(0.0, at("pesos") + 0.1), (t1 - 0.25, S["alcaldia"][0] - 0.05)])
