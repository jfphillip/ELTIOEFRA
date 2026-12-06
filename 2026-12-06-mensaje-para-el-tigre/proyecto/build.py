"""Mensaje para el Tigre — niño ganadero (2026-12-06). Dos clips del niño + foto CC0 de Abelardo. Tono positivo."""
import sys
sys.path.insert(0, "/home/user/ELTIOEFRA/herramientas")
from hf_base import Video
W = sys.argv[1]
END = 4.0
CSS = '''
#hook{left:70px;right:130px;top:230px}
#hook .kick{display:inline-block;background:#E4002B;color:#fff;font:900 42px "IDB";letter-spacing:.04em;padding:10px 22px;border-radius:8px}
#hook .bw{color:#FFD400;font:900 92px/1 "IDB";-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6);margin-top:12px;white-space:nowrap}
#hook .sub{color:#fff;font:900 64px "IDB";-webkit-text-stroke:3px #0b1430;paint-order:stroke fill;margin-top:6px}
#pills{left:70px;right:130px;top:250px}
#pills .pl{display:inline-block;background:rgba(6,12,32,.9);color:#fff;font:900 56px "IDB";padding:14px 26px;border-radius:14px;border-left:10px solid #FFD400;margin-bottom:14px}
#flag{left:0;right:0;top:0;bottom:0}
#flag div{position:absolute;left:0;width:1080px;transform-origin:0 50%;opacity:.28}
#fp{left:0;right:0;top:0;bottom:0}
#fp .big{position:absolute;left:70px;right:130px;top:300px;text-align:center;color:#FFD400;font:900 118px/1.02 "IDB";-webkit-text-stroke:4px #0b1430;paint-order:stroke fill;text-shadow:0 10px 30px rgba(0,0,0,.6)}
#fin{inset:0;z-index:12}
#fin img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 25%}
#fin .sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,12,32,.15) 0%,rgba(6,12,32,.35) 45%,rgba(6,12,32,.95) 75%)}
#fin .box{position:absolute;left:70px;right:130px;top:1060px;text-align:center}
#fin .a{color:#fff;font:800 40px "IDX";letter-spacing:.06em}
#fin .b{color:#FFD400;font:900 76px/1.02 "IDB";margin:8px 0 18px}
#fin .c{display:inline-block;background:#FFD400;color:#0b1430;font:900 46px "IDB";padding:16px 30px;border-radius:999px}
#fin .d{color:#fff;font:700 34px "IB";margin-top:16px;opacity:.9}
'''
v = Video(W, end_card=END, extra_css=CSS)
S, SE, at = v.secs, v.speech_end, v.at
def pop(id_, t, sfx="pop"):
    v.js(f'tl.fromTo("#{id_}",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{t:.3f});'); v.sfx(sfx, t)
def slide(id_, t, sfx="swipe"):
    v.js(f'tl.fromTo("#{id_}",{{x:-1300}},{{x:0,duration:.25,ease:"power3.out"}},{t:.3f});'); v.sfx(sfx, t)

# HOOK — clip 1 (boy at the arena)
H1 = S["ganaderos"][0]
v.el(v.clip("hook", 0.0, H1 - 0.05, '<div id="hk0" class="kick">🐯 MENSAJE PARA EL TIGRE</div><div id="hw" class="bw">PRESIDENTE<br>ABELARDO:</div><div id="hs" class="sub">ESTO ES PARA USTED</div>', "card", 4))
v.js('tl.fromTo("#hk0",{x:-400,opacity:0},{x:0,opacity:1,duration:.2,ease:"power3.out"},0);'); v.sfx("hit", 0.0)
v.js('tl.fromTo("#hw",{scale:1.8,opacity:0},{scale:1,opacity:1,duration:.22,ease:"power4.in"},0.35);'); v.sfx("thump", 0.4)
v.js('tl.fromTo("#hs",{y:40,opacity:0},{y:0,opacity:1,duration:.25,ease:"power3.out"},1.6);'); v.sfx("swipe", 1.6)
v.js('tl.fromTo("#vz",{scale:1.12},{scale:1.0,duration:.5,ease:"power3.out"},0);')
v.cam(0.94, 1.06, .2); v.cam(3.28, 1.12, .22)
# Clip 2 — wide shot, the boy is small at bottom-left: push in to him (origin top-left, child ~15%/80%)
v.flash(H1)
v.js(f'tl.set("#vz",{{transformOrigin:"0% 0%",scale:1,x:0,y:0}},{H1:.3f});')
v.js(f'tl.to("#vz",{{scale:1.6,y:-1152,duration:1.2,ease:"power2.inOut"}},{H1 + 0.3:.3f});'); v.sfx("whoosh", H1 + 0.3)
v.el(v.clip("pills", at("Somos") - 0.05, S["patria"][0] - 0.05, '<div id="p1" class="pl">🐄 SOMOS GANADEROS</div><br><div id="p2" class="pl">🤠 EL GANADERO MÁS CHIQUITO</div>', "card", 5))
slide("p1", at("ganaderos") - 0.1); slide("p2", at("chiquitico,") - 0.1)
# Clip 2 — "y ese país es Colombia. ¡Firme por la patria!": wide again, flag sweep, slogan
P0 = S["patria"][0]
v.flash(P0)
v.js(f'tl.set("#vz",{{scale:1,x:0,y:0}},{P0:.3f});')
t_col, t_fir = at("Colombia."), at("¡Firme")
v.el(v.clip("flag", t_col - 0.1, SE, '<div id="f1" style="top:0;height:960px;background:#FFD400"></div><div id="f2" style="top:960px;height:480px;background:#0038A8"></div><div id="f3" style="top:1440px;height:480px;background:#CE1126"></div>', "card", 3, 'data-layout-allow-overlap'))
for k, s in enumerate(("#f1", "#f2", "#f3")):
    v.js(f'tl.fromTo("{s}",{{scaleX:0}},{{scaleX:1,duration:.45,ease:"power3.out"}},{t_col - 0.1 + k * 0.08:.3f});')
v.sfx("whoosh", t_col - 0.15)
v.el(v.clip("fp", t_fir - 0.1, SE, '<div id="fpb" class="big">¡FIRME POR<br>LA PATRIA!</div>', "card", 5))
v.js(f'tl.fromTo("#fpb",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.in"}},{t_fir - 0.1:.3f});'); v.sfx("hit", t_fir - 0.1)
v.js(f'tl.fromTo("#fp",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{t_fir + 0.15:.3f});')
# his key line: push back in to the boy so his face is on screen while he says it
v.js(f'tl.to("#vz",{{scale:1.6,y:-1152,duration:.6,ease:"power2.inOut"}},{t_col + 0.2:.3f});')
v.sfx("riser", SE - 1.0)
# END — Abelardo (CC0) + viral call to action
v.el(v.clip("fin", SE, v.D, '<img id="fimg" src="assets/img/abelardo.jpg"><div class="sh"></div><div class="box"><div id="fa" class="a">PRESIDENTE ABELARDO DE LA ESPRIELLA</div><div id="fb" class="b">LOS NIÑOS GANADEROS<br>ESTÁN CON USTED 🇨🇴</div><div id="fc" class="c">🐯 AYÚDANOS A QUE LE LLEGUE AL TIGRE</div><div id="fd" class="d">Comparte y etiqueta al presidente · El Tío Efra</div></div>', "card", 7))
v.js(f'tl.fromTo("#fimg",{{scale:1.2,opacity:0}},{{scale:1.05,opacity:1,duration:{END:.2f},ease:"none"}},{SE:.3f});'); v.flash(SE)
v.js(f'["#fa","#fb","#fc","#fd"].forEach((s,i)=>tl.fromTo(s,{{y:60,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"power3.out"}},{SE + 0.25:.3f}+i*.25));')
v.js(f'tl.fromTo("#fc",{{scale:1}},{{scale:1.06,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{SE + 1.6:.3f});')
v.sfx("hit", SE); v.sfx("pop", SE + 1.0)
v.cues["modo"] = "mayor"
v.write(build_t=P0, no_caps=[(t_fir - 0.12, SE)])
