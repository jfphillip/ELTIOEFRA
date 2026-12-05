"""Justicia: jueces por mérito (2026-12-05, dos selfies unidos). hf_base + Wikimedia Commons."""
import sys
sys.path.insert(0, "/home/user/ELTIOEFRA/herramientas")
from hf_base import Video
W = sys.argv[1]
CSS = '''
#hook{left:70px;right:130px;top:250px}
#hook .kick{display:inline-block;background:#E4002B;color:#fff;font:900 40px "IDB";letter-spacing:.06em;padding:10px 22px;border-radius:8px}
#hook .bw{color:#FFD400;font:900 112px/1 "IDB";-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6);margin-top:12px;white-space:nowrap}
#hook .chip{display:inline-block;margin-top:16px;background:#E4002B;color:#fff;font:900 56px "IDB";padding:10px 24px;border-radius:12px}
#mon{left:0;right:0;top:0;bottom:0}
#mon .bill{position:absolute;width:190px;height:92px;border-radius:10px;background:linear-gradient(135deg,#2f7d4f,#1b5e3a);border:4px solid #a7d9b6;box-shadow:0 10px 30px rgba(0,0,0,.4);display:flex;align-items:center;justify-content:center;color:#d9f5e2;font:900 46px "IDB"}
#nada{left:0;right:0;top:0;bottom:0}
#nada .stamp{top:1060px;font-size:76px}
#bar{left:70px;top:150px}
.lab{left:70px;top:1120px}
#tra{left:70px;right:130px;top:250px;text-align:center}
#jus{left:0;right:0;top:0;bottom:0}
#jus .big{position:absolute;left:70px;right:130px;top:260px;text-align:center;color:#FFD400;font:900 140px "IDB";-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6)}
#cor{left:0;right:0;top:0;bottom:0}
#cor .stamp{top:300px;font-size:50px}
#obj{left:70px;right:130px;top:250px;text-align:center}
#obj .k{display:inline-block;background:rgba(6,12,32,.92);color:#fff;font:900 42px "IDB";letter-spacing:.08em;padding:10px 22px;border-radius:10px}
#obj .t{color:#FFD400;font:900 84px/1.02 "IDB";-webkit-text-stroke:3px #0b1430;paint-order:stroke fill;text-shadow:0 8px 24px rgba(0,0,0,.5);margin-top:10px}
#obj .x{display:inline-block;margin-top:12px;background:#E4002B;color:#fff;font:900 46px "IDB";padding:8px 20px;border-radius:10px}
#jue{left:70px;right:130px;top:250px;text-align:center}
#prob{left:0;right:0;top:0;bottom:0}
#prob .stamp{top:300px;font-size:56px}
#mer{left:70px;right:130px;top:250px}
#mer .row{display:flex;align-items:center;gap:20px;background:rgba(6,12,32,.9);border-radius:14px;padding:14px 24px;margin-bottom:12px;color:#fff;font:900 62px "IDB"}
#mer .ic{width:66px;height:66px;border-radius:50%;background:#18B45B;display:flex;align-items:center;justify-content:center;font:900 42px "IDB";flex:none}
#mer .vt{color:#FFD400;font:900 40px "IDB";letter-spacing:.1em;margin-bottom:12px;text-shadow:0 3px 10px #000}
#ojo{left:0;right:0;top:0;bottom:0}
#ojo .stamp{top:300px;font-size:100px}
'''
v = Video(W, fixes={"mucha": "Mucha", "escondidos": "escogidos", "Ojo": "¡Ojo,", "cuidado.": "cuidado!"}, extra_css=CSS)
S, SE, at = v.secs, v.speech_end, v.at
def pop(id_, t, sfx="pop"):
    v.js(f'tl.fromTo("#{id_}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{t:.3f});'); v.sfx(sfx, t)
def slide(id_, t, sfx="swipe"):
    v.js(f'tl.fromTo("#{id_}",{{x:-1300}},{{x:0,duration:.25,ease:"power3.out"}},{t:.3f});'); v.sfx(sfx, t)
def stamp(id_, t, rot=-6):
    v.js(f'tl.fromTo("#{id_}",{{xPercent:-50,scale:3,rotation:{rot * 2},opacity:0}},{{xPercent:-50,scale:1,rotation:{rot},opacity:1,duration:.2,ease:"power4.in"}},{t:.3f});'); v.sfx("hit", t)
def shake(id_, t):
    v.js(f'tl.fromTo("#{id_}",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{t:.3f});')

# HOOK over Lady Justice: MUCHA CORRUPCIÓN → bills rain on "dinero robado" → «Y NO HACEN NADA»
H1 = S["aspecto"][0]; t_cor, t_din, t_nada = at("corrupción"), at("dinero"), at("no")
v.el(v.clip("cutH", 0.0, H1, '<img id="imcutH" src="assets/img/j2.jpg" style="object-position:42% 40%"><div class="shade"></div>', "cut", 2))
v.js(f'cut("#cutH","#imcutH",0,{H1:.3f},0,-2);'); v.flash(H1)
v.el(v.clip("hook", 0.0, H1, '<div id="hk0" class="kick">● LA JUSTICIA</div><div id="hw1" class="bw">MUCHA</div><div id="hw2" class="bw">CORRUPCIÓN</div><div id="hc" class="chip">DINERO ROBADO</div>', "card", 4))
v.js('tl.fromTo("#hk0",{x:-300,opacity:0},{x:0,opacity:1,duration:.18,ease:"power3.out"},0);'); v.sfx("hit", 0.0)
v.js('tl.fromTo("#hw1",{scale:2.2,opacity:0},{scale:1,opacity:1,duration:.18,ease:"power4.in"},0.0);')
v.js(f'tl.fromTo("#hw2",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.18,ease:"power4.in"}},{t_cor - 0.05:.3f});'); v.sfx("thump", t_cor); shake("hook", t_cor + 0.15)
v.js(f'tl.fromTo("#hc",{{x:-900}},{{x:0,duration:.25,ease:"power3.out"}},{t_din - 0.05:.3f});'); v.sfx("swipe", t_din - 0.05)
bills = "".join(f'<div class="bill" id="b{k}" style="left:{60 + (k * 173) % 800}px;top:0px">$</div>' for k in range(10))
v.el(v.clip("mon", t_din - 0.3, t_nada - 0.05, bills, "card", 3, 'data-layout-allow-overlap'))
for k in range(10):
    v.js(f'tl.fromTo("#b{k}",{{y:-200,rotation:{(-1) ** k * 30}}},{{y:2100,rotation:{(-1) ** k * -20},duration:1.1,ease:"power1.in"}},{t_din - 0.3 + k * 0.08:.3f});')
v.sfx("whoosh", t_din - 0.2)
v.el(v.clip("nada", t_nada - 0.05, H1, '<div id="ns" class="stamp">«Y NO HACEN NADA»</div>', "card", 6)); stamp("ns", t_nada - 0.05)
# bar
v.el(v.clip("bar", H1, SE, '<div class="dot"></div><div class="t">EL TÍO <b>EFRA</b> · OPINIÓN</div>', "card", 4))
v.js(f'tl.fromTo("#bar",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.25}},{H1:.3f});tl.fromTo("#vz",{{scale:1.15}},{{scale:1.0,duration:.4,ease:"power3.out"}},{H1:.3f});')
# Abelardo → tiene que transformar → LA JUSTICIA over the Palacio de Justicia
t_pre, t_tra, t_es = at("presidente"), at("transformar"), at("es", at("transformar"))
v.cutaway("cutA", t_pre - 0.1, t_es - 0.1, "j5.jpg", pos="50% 30%", x0=0, x1=0)
v.el(v.clip("labA", t_pre - 0.05, t_es - 0.1, '<div id="laA" class="p">Presidente Abelardo</div>', "card lab", 5)); pop("laA", t_pre - 0.05)
v.el(v.clip("tra", t_tra - 0.1, t_es - 0.1, '<div id="tq" class="q">TIENE QUE TRANSFORMAR…</div>', "card", 5)); pop("tq", t_tra - 0.1)
v.cutaway("cutJ", t_es - 0.1, S["plata"][0] - 0.05, "j1.jpg", pos="45% 50%", x0=0, x1=-3)
v.el(v.clip("jus", at("justicia") - 0.15, S["plata"][0] - 0.05, '<div id="jb" class="big">LA JUSTICIA</div>', "card", 5))
v.js(f'tl.fromTo("#jb",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.2,ease:"power4.in"}},{at("justicia") - 0.15:.3f});'); v.sfx("hit", at("justicia") - 0.15)
# Plata para corromper jueces → gavel
P0 = S["plata"][0]; t_pla, t_corr = at("plata"), at("corromper")
v.js(f'tl.set("#vz",{{scale:1.0}},{P0:.3f});')
v.cutaway("cutG", t_pla - 0.1, S["pais"][0] - 0.05, "j3.jpg", pos="45% 50%", x0=0, x1=0)
v.el(v.clip("cor", t_corr - 0.1, S["pais"][0] - 0.05, '<div id="cs" class="stamp">PLATA PARA CORROMPER JUECES</div>', "card", 6)); stamp("cs", t_corr - 0.1)
# El país: dificultades → objetivo: un país grande y poderoso (framing switch)
C0 = S["pais"][0]; t_dif, t_obj, t_gra = at("dificultades"), at("objetivo"), at("grande")
v.js(f'tl.set("#vz",{{scale:1.1}},{C0:.3f});')
v.el(v.clip("dif", t_dif - 0.1, at("y", t_dif) - 0.05, '<div id="dq" class="q">UNA SERIE DE DIFICULTADES</div>', "card", 5, 'style="left:70px;right:130px;top:250px;text-align:center"')); pop("dq", t_dif - 0.1)
X0 = at("y", t_dif) - 0.05
v.js(f'tl.set("#vz",{{scale:1.0}},{X0:.3f});'); v.flash(X0)
v.el(v.clip("obj", t_obj - 0.1, S["elegidos"][0] - 0.05, '<div id="ok" class="k">EL OBJETIVO</div><div id="ot" class="t">UN PAÍS GRANDE<br>Y PODEROSO</div><div id="ox" class="x">✖ NO LO VAMOS A LOGRAR</div>', "card", 5))
slide("ok", t_obj - 0.1); pop("ot", t_gra - 0.1, "thump")
v.js(f'tl.fromTo("#ox",{{y:30,opacity:0}},{{y:0,opacity:1,duration:.22}},{t_gra + 0.6:.3f});'); v.sfx("buzz", t_gra + 0.6)
# Jueces elegidos por políticos → Capitolio
E0 = S["elegidos"][0]; t_jue, t_ele, t_pol, t_no = at("jueces", E0), at("elegidos"), at("políticos"), at("no", at("políticos"))
v.js(f'tl.set("#vz",{{scale:1.1}},{E0:.3f});'); v.flash(E0)
v.el(v.clip("jue", t_jue - 0.1, t_ele - 0.15, '<div id="jq" class="q">MIENTRAS LOS JUECES…</div>', "card", 5)); pop("jq", t_jue - 0.1)
v.cutaway("cutC", t_ele - 0.15, t_no - 0.05, "j4.jpg", pos="50% 40%", x0=0, x1=0)
v.el(v.clip("labC", t_ele, t_no - 0.05, '<div id="laC" class="p">Elegidos por los políticos</div>', "card lab", 5)); pop("laC", t_ele)
v.js(f'tl.set("#vz",{{scale:1.0}},{t_no - 0.05:.3f});')
v.el(v.clip("prob", t_no - 0.05, S["merito"][0] - 0.05, '<div id="ps" class="stamp">NO SE VA A ACABAR EL PROBLEMA</div>', "card", 6)); stamp("ps", at("acabar") - 0.2)
v.cam(at("problema"), 1.16)
# Mérito y academia → graduation
M0 = S["merito"][0]; t_mer, t_aca, t_ojo = at("mérito"), at("academia"), at("¡Ojo,")
v.js(f'tl.set("#vz",{{scale:1.08}},{M0:.3f});'); v.flash(M0)
v.el(v.clip("dij", at("dijeron") - 0.1, at("jueces", M0) - 0.15, '<div id="djq" class="q">«ESO YA LO DIJERON HACE AÑOS»</div>', "card", 5, 'style="left:70px;right:130px;top:250px;text-align:center"')); pop("djq", at("dijeron") - 0.1)
G0 = at("jueces", M0) - 0.15
v.cutaway("cutU", G0, t_ojo - 0.05, "j6.jpg", pos="45% 50%", x0=0, x1=-2)
v.el(v.clip("mer", t_mer - 0.15, t_ojo - 0.05, '<div id="mv" class="vt">JUECES ESCOGIDOS POR…</div><div id="m1" class="row"><div class="ic">✔</div>MÉRITO</div><div id="m2" class="row"><div class="ic">✔</div>LA ACADEMIA</div>', "card", 5))
v.js(f'tl.fromTo("#mv",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.2}},{G0 + 0.1:.3f});')
slide("m1", t_mer - 0.15); slide("m2", t_aca - 0.15)
# ¡OJO, CUIDADO!
v.js(f'tl.set("#vz",{{scale:1.0}},{t_ojo - 0.05:.3f});')
v.el(v.clip("ojo", t_ojo - 0.05, SE, '<div id="os" class="stamp">¡OJO, CUIDADO!</div>', "card", 6)); stamp("os", t_ojo - 0.05); shake("ojo", t_ojo + 0.2)
v.cam(t_ojo, 1.22)
v.sfx("riser", t_ojo - 1.0)
# END
v.el(v.clip("end", SE, v.D, '<div id="eb" class="bgd"></div><div class="box"><div id="e1" class="a">¿JUECES POR MÉRITO?</div><div id="e2" class="b">¿Y TÚ QUÉ OPINAS?</div><div id="e3" class="c">COMENTA 👇</div><div id="e4" class="flag"><div style="flex:2;background:#FFD400"></div><div style="flex:1;background:#0038A8"></div><div style="flex:1;background:#E4002B"></div></div><div id="e5" class="cta">SÍGUEME Y COMPARTE</div><div id="e6" class="s">El Tío Efra</div></div>', "card", 7))
v.js(f'tl.fromTo("#eb",{{opacity:0}},{{opacity:1,duration:.25}},{SE:.3f});')
v.js(f'["#e1","#e2","#e3","#e4","#e5","#e6"].forEach((s,i)=>tl.fromTo(s,{{y:60,opacity:0}},{{y:0,opacity:1,duration:.28,ease:"power3.out"}},{SE + 0.08:.3f}+i*.12));')
v.js(f'tl.fromTo("#e5",{{scale:1}},{{scale:1.07,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{SE + 1.0:.3f});')
v.sfx("hit", SE); v.sfx("pop", SE + 0.6)
v.write(build_t=S["pais"][0], no_caps=[(0.0, at("mucha", 1.0) - 0.05), (at("justicia") - 0.2, S["plata"][0] - 0.05), (t_ojo - 0.06, SE)])
