"""¿Más pena que gloria? — crítica al alcalde Galán (2026-12-04). hf_base + Wikimedia Commons."""
import sys
sys.path.insert(0, "/home/user/ELTIOEFRA/herramientas")
from hf_base import Video
W = sys.argv[1]
CSS = '''
#hook{left:70px;right:130px;top:930px}
#hook .kick{display:inline-block;background:#E4002B;color:#fff;font:900 40px "IDB";letter-spacing:.06em;padding:10px 22px;border-radius:8px}
#hook .bw{color:#FFD400;font:900 120px/1 "IDB";-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6);margin-top:12px;white-space:nowrap}
#hook .bw2{position:relative;display:inline-block;color:#fff;font:900 104px/1 "IDB";-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6);white-space:nowrap}
#hook .strike{position:absolute;left:-10px;right:-10px;top:50%;height:16px;background:#E4002B;border-radius:8px;transform-origin:0 50%}
#bar{left:70px;top:150px}
.lab{left:70px;top:1120px}
#des{left:0;right:0;top:0;bottom:0}
#des .stamp{top:300px;font-size:66px}
#lst{left:70px;right:130px;top:250px}
#lst .row{display:flex;align-items:center;gap:20px;background:rgba(6,12,32,.9);border-radius:14px;padding:14px 24px;margin-bottom:12px;color:#fff;font:900 60px "IDB"}
#lst .ic{width:66px;height:66px;border-radius:50%;background:#E4002B;display:flex;align-items:center;justify-content:center;font:900 42px "IDB";flex:none}
#lst .vt{color:#FFD400;font:900 40px "IDB";letter-spacing:.1em;margin-bottom:12px;text-shadow:0 3px 10px #000}
#izq{left:70px;right:130px;top:250px;text-align:center}
#bal{left:0;right:0;top:0;bottom:0}
#bal .card{position:absolute;left:190px;width:640px;top:240px;background:#fff;border-radius:18px;box-shadow:0 24px 60px rgba(0,0,0,.45);padding:24px 30px;border-top:14px solid #0038A8}
#bal .h{color:#0b1430;font:900 40px "IDB";letter-spacing:.06em;text-align:center}
#bal .s{color:#555;font:600 28px "IS";text-align:center;margin-top:4px}
#bal .opt{display:flex;align-items:center;gap:22px;margin-top:22px;color:#0b1430;font:900 48px "IDB"}
#bal .box{width:84px;height:84px;border:6px solid #0b1430;border-radius:10px;display:flex;align-items:center;justify-content:center;color:#18B45B;font:900 76px "IDB";flex:none}
#ok{left:70px;right:130px;top:250px}
#ok .row{display:flex;align-items:center;gap:20px;background:rgba(6,12,32,.9);border-radius:14px;padding:14px 24px;margin-bottom:12px;color:#fff;font:900 60px "IDB"}
#ok .ic{width:66px;height:66px;border-radius:50%;background:#18B45B;display:flex;align-items:center;justify-content:center;font:900 42px "IDB";flex:none}
#hor{left:0;right:0;top:0;bottom:0}
#hor .stamp{top:300px;font-size:54px}
'''
v = Video(W, fixes={"ciudad,": "ciudad,"}, extra_css=CSS)
S, SE, at = v.secs, v.speech_end, v.at
def pop(id_, t, sfx="pop"):
    v.js(f'tl.fromTo("#{id_}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{t:.3f});'); v.sfx(sfx, t)
def slide(id_, t, sfx="swipe"):
    v.js(f'tl.fromTo("#{id_}",{{x:-1300}},{{x:0,duration:.25,ease:"power3.out"}},{t:.3f});'); v.sfx(sfx, t)
def stamp(id_, t, rot=-6):
    v.js(f'tl.fromTo("#{id_}",{{xPercent:-50,scale:3,rotation:{rot * 2},opacity:0}},{{xPercent:-50,scale:1,rotation:{rot},opacity:1,duration:.2,ease:"power4.in"}},{t:.3f});'); v.sfx("hit", t)

# HOOK: Galán + ¿MÁS PENA QUE GLORIA? (GLORIA struck through)
t_pena, t_glo = at("pena"), at("gloria"); H1 = round(t_glo + 0.75, 3)   # hold the struck-through GLORIA before cutting
v.el(v.clip("cutH", 0.0, H1, '<img id="imcutH" src="assets/img/galan.jpg" style="object-position:50% 25%"><div class="shade"></div>', "cut", 2))
v.js(f'cut("#cutH","#imcutH",0,{H1:.3f},0,0);')
v.el(v.clip("hook", 0.0, H1, '<div id="hk0" class="kick">● ALCALDE GALÁN</div><div id="hw1" class="bw">¿MÁS PENA</div><div id="hw2" class="bw2">QUE GLORIA?<div id="hst" class="strike"></div></div>', "card", 4))
v.js('tl.fromTo("#hk0",{x:-300,opacity:0},{x:0,opacity:1,duration:.18,ease:"power3.out"},0);'); v.sfx("hit", 0.0)
v.js(f'tl.fromTo("#hw1",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.18,ease:"power4.in"}},{t_pena - 0.3:.3f});'); v.sfx("thump", t_pena - 0.15)
v.js(f'tl.fromTo("#hw2",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.18,ease:"power4.in"}},{t_glo - 0.25:.3f});')
v.js(f'tl.fromTo("#hst",{{scaleX:0}},{{scaleX:1,duration:.22,ease:"power3.out"}},{t_glo + 0.05:.3f});'); v.sfx("buzz", t_glo + 0.05)
v.js(f'tl.fromTo("#hook",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{t_glo + 0.25:.3f});')
# bar
v.el(v.clip("bar", H1, SE, '<div class="dot"></div><div class="t">EL TÍO <b>EFRA</b> · OPINIÓN</div>', "card", 4))
v.js(f'tl.fromTo("#bar",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:.25}},{H1:.3f});')
# DESASTRE over the skyline, then ✖ list while the background changes (patrol, traffic, face)
t_des, t_seg, t_vias, t_pol = at("desastre"), at("seguridad"), at("vías"), at("política")
v.cutaway("cutS", H1 - 0.05, t_seg - 0.1, "skyline.jpg", pos="40% 50%", x0=0, x1=-3)
v.el(v.clip("labS", max(at("ciudad") - 0.05, H1 + 0.1), t_seg - 0.1, '<div id="laS" class="p">Bogotá</div>', "card lab", 5)); pop("laS", max(at("ciudad") - 0.05, H1 + 0.1))
v.el(v.clip("des", t_des - 0.1, t_seg - 0.1, '<div id="ds" class="stamp">UN COMPLETO DESASTRE</div>', "card", 6)); stamp("ds", t_des - 0.1)
v.cutaway("cutPo", t_seg - 0.1, t_vias - 0.1, "policia.jpg", pos="50% 50%", x0=0, x1=0)
v.cutaway("cutT", t_vias - 0.1, t_pol - 0.1, "trafico.jpg", pos="60% 50%", x0=0, x1=-2)
D1 = S["izquierda"][0]
v.el(v.clip("lst", t_seg - 0.1, D1 - 0.05, '<div id="lv" class="vt">UN DESASTRE EN…</div><div id="l1" class="row"><div class="ic">✖</div>SEGURIDAD</div><div id="l2" class="row"><div class="ic">✖</div>VÍAS</div><div id="l3" class="row"><div class="ic">✖</div>POLÍTICA SOCIAL</div>', "card", 5))
v.js(f'tl.fromTo("#lv",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.2}},{t_seg - 0.1:.3f});')
slide("l1", t_seg - 0.08, "buzz"); slide("l2", t_vias - 0.08, "buzz"); slide("l3", t_pol - 0.08, "buzz")
# ¿LA IZQUIERDA ES LA SOLUCIÓN? — framing switch
v.js(f'tl.set("#vz",{{scale:1.1}},{D1:.3f});'); v.flash(D1)
t_izq = at("izquierda")
v.el(v.clip("izq", t_izq - 0.15, S["berraco"][0] - 0.05, '<div id="iq" class="q">¿LA IZQUIERDA ES LA SOLUCIÓN?</div>', "card", 5)); pop("iq", t_izq - 0.15)
v.cam(at("problemas"), 1.2)
# BALLOT: próximas elecciones → ✔ on "berraco"
B0 = S["berraco"][0]; t_ele, t_ber = at("elecciones"), at("berraco")
v.js(f'tl.set("#vz",{{scale:1.0}},{B0:.3f});'); v.flash(B0)
v.el(v.clip("bal", at("próximas") - 0.2, S["verdad"][0] - 0.05, '<div class="card" id="bc"><div class="h">PRÓXIMAS ELECCIONES</div><div class="s">Alcaldía de Bogotá</div><div class="opt"><div class="box"><span id="bx">✔</span></div>ALGUIEN BERRACO</div></div>', "card", 5))
v.js(f'tl.fromTo("#bc",{{y:-500,rotation:-6,opacity:0}},{{y:0,rotation:-2,opacity:1,duration:.35,ease:"back.out(1.6)"}},{at("próximas") - 0.2:.3f});'); v.sfx("whoosh", at("próximas") - 0.25)
v.js(f'tl.fromTo("#bx",{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.18,ease:"back.out(3)"}},{t_ber:.3f});'); v.sfx("hit", t_ber)
v.cam(t_ber, 1.16)
# ✔ CONOCIMIENTO / ✔ GANAS, then Liévano: una Bogotá diferente
V0 = S["verdad"][0]; t_con, t_gan, t_bog = at("conocimiento"), at("ganas"), at("Bogotá")
v.js(f'tl.set("#vz",{{scale:1.0}},{V0:.3f});'); v.flash(V0)   # clear framing jump (1.16 -> 1.0): 1.16 -> 1.08 was not read as a cut
v.el(v.clip("ok", t_con - 0.1, t_bog - 0.1, '<div id="o1" class="row"><div class="ic">✔</div>CONOCIMIENTO</div><div id="o2" class="row"><div class="ic">✔</div>GANAS</div>', "card", 5))
slide("o1", t_con - 0.1); slide("o2", t_gan - 0.1)
v.cutaway("cutL", t_bog - 0.1, S["cierre"][0] - 0.05, "lievano.jpg", pos="35% 50%", x0=0, x1=-3)
v.el(v.clip("labL", at("diferente") - 0.1, S["cierre"][0] - 0.05, '<div id="laL" class="p">Una Bogotá diferente</div>', "card lab", 5)); pop("laL", at("diferente") - 0.1)
# ¡QUÉ HORROR, SEÑOR GALÁN!
C0 = S["cierre"][0]
v.js(f'tl.set("#vz",{{scale:1.0}},{C0:.3f});')
v.el(v.clip("hor", C0, SE, '<div id="hs" class="stamp">¡QUÉ HORROR, SEÑOR GALÁN!</div>', "card", 6)); stamp("hs", C0 + 0.02)
v.js(f'tl.fromTo("#hor",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{C0 + 0.25:.3f});')
v.cam(C0 + 0.05, 1.22)
v.sfx("riser", C0 - 1.0)
# END
v.el(v.clip("end", SE, v.D, '<div id="eb" class="bgd"></div><div class="box"><div id="e1" class="a">¿PENA O GLORIA?</div><div id="e2" class="b">¿Y TÚ QUÉ OPINAS?</div><div id="e3" class="c">COMENTA 👇</div><div id="e4" class="flag"><div style="flex:2;background:#FFD400"></div><div style="flex:1;background:#0038A8"></div><div style="flex:1;background:#E4002B"></div></div><div id="e5" class="cta">SÍGUEME Y COMPARTE</div><div id="e6" class="s">El Tío Efra</div></div>', "card", 7))
v.js(f'tl.fromTo("#eb",{{opacity:0}},{{opacity:1,duration:.25}},{SE:.3f});')
v.js(f'["#e1","#e2","#e3","#e4","#e5","#e6"].forEach((s,i)=>tl.fromTo(s,{{y:60,opacity:0}},{{y:0,opacity:1,duration:.28,ease:"power3.out"}},{SE + 0.08:.3f}+i*.12));')
v.js(f'tl.fromTo("#e5",{{scale:1}},{{scale:1.07,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{SE + 1.0:.3f});')
v.sfx("hit", SE); v.sfx("pop", SE + 0.6)
v.write(build_t=S["berraco"][0], no_caps=[(t_pena - 0.35, H1), (C0 - 0.01, SE)])
