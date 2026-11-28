"""Build the HyperFrames page for the Lafaurie/Cepeda video from words.json + sections.json.
Also writes cues.json (sound-effect times) for audio_synth.py."""
import json, sys, html, re, unicodedata
W = sys.argv[1]
words = json.load(open(f"{W}/words.json"))
secs = json.load(open(f"{W}/sections.json"))
SPEECH_END = secs["cierre"][1]
END_CARD = 3.0
D = round(SPEECH_END + END_CARD, 2)

fix = {"Forí": "Lafaurie", "Espella": "Espriella", "Espella?": "Espriella?", "¿el": "el", "republicano": "Republicano,", "será": "¿será"}
for w in words:
    w["text"] = fix.get(w["text"], w["text"])
# "José Félix La Forí" -> merge "La"+"Lafaurie"
out = []
for w in words:
    if w["text"] == "Lafaurie" and out and out[-1]["text"] in ("La", "la") and out[-2]["text"] in ("de", "Félix"):
        out[-1] = {"text": "Lafaurie", "start": out[-1]["start"], "end": w["end"]}
        continue
    out.append(w)
words = out
# Whisper sometimes returns zero-length words (start == end == next start): give them room before the next word,
# or the caption group ends up with duration 0 and HyperFrames keeps it on screen for the rest of the video.
for i, w in enumerate(words):
    if w["end"] - w["start"] < 0.06:
        prev_end = words[i - 1]["end"] if i else 0.0
        w["start"] = max(prev_end, w["start"] - 0.2)
        w["end"] = max(w["end"], w["start"] + 0.1)

def norm(s): return re.sub(r"[^a-zñ]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
def at(word, after=0.0):
    for w in words:
        if w["start"] >= after - 1e-6 and norm(w["text"]) == norm(word): return w["start"]
    raise SystemExit(f"anchor not found: {word} after {after}")

# ---- anchors (seconds in the output) ----
A = dict(
    conv=at("Convicciones"), conven=at("conveniencias"), poder=at("poder"),
    foto=at("polémica"), cepeda1=at("Cepeda"), afecta=at("afecta"), cabal1=at("Cabal"),
    news1=secs["news1"][0], pedir=at("pedirle"), cabal2=at("María", secs["news1"][0]),
    sabe=at("Sabe"), ni=at("Ni"), confio=at("confío"),
    va=at("Va"), ivan=at("Iván"), quien=at("quien"), enemigo=at("enemigo"),
    coh=secs["coher"][0], coher=at("coherencia", secs["coher"][0]), integ=at("integridad"),
    transp=at("transparencia"), hon=at("honestidad"), viendo=at("viendo"),
    partido=at("partido"), repub=at("Republicano"), sera=at("será", secs["partido"][0]), boca=at("boca", secs["partido"][0]),
    cierre=secs["cierre"][0], mucha=at("mucha"),
)
A = {k: round(v, 3) for k, v in A.items()}
print(A)

# ---- captions ----
groups, cur = [], []
for i, w in enumerate(words):
    cur.append(w); nxt = words[i + 1] if i + 1 < len(words) else None
    nl = sum(len(x["text"]) + 1 for x in cur) + (len(nxt["text"]) if nxt else 0)
    if len(cur) >= 3 or nl > 16 or w["text"][-1] in ",.!?" or nxt is None or nxt["start"] - w["end"] > 0.45:
        groups.append(cur); cur = []
cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    st = max(0.0, g[0]["start"] - 0.04)
    nst = groups[gi + 1][0]["start"] - 0.04 if gi + 1 < len(groups) else SPEECH_END
    en = max(min(nst, g[-1]["end"] + 0.5, SPEECH_END), st + 0.15)
    spans = "".join(f'<span class="w" id="w{gi}_{k}">{html.escape(x["text"].upper())}</span>' for k, x in enumerate(g))
    cap_html.append(f'<div id="cap{gi}" class="clip cap" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="9"><div class="capin" id="ci{gi}">{spans}</div></div>')
    cap_js.append(f'tl.fromTo("#ci{gi}",{{scale:.8,y:22,opacity:0}},{{scale:1,y:0,opacity:1,duration:.14,ease:"back.out(2)"}},{st:.3f});')
    for k, x in enumerate(g):
        cap_js.append(f'tl.fromTo("#w{gi}_{k}",{{color:"#ffffff",scale:1}},{{color:"#FFD400",scale:1.08,duration:.07}},{x["start"]:.3f});')
        if k < len(g) - 1:
            cap_js.append(f'tl.to("#w{gi}_{k}",{{color:"#ffffff",scale:1,duration:.07}},{g[k + 1]["start"]:.3f});')

def clip(id_, t0, t1, inner, cls="card", track=5, extra=""):
    return f'<div id="{id_}" class="clip {cls}" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="{track}" {extra}>{inner}</div>'

a = A
N1, N1E = secs["news1"]; N2, N2E = secs["news2"]
el = []
# cutaways (photos)
el.append(clip("cutH", 0.0, 2.0, '<img id="imH" src="assets/img/p1.jpg" style="object-position:20% 40%"><div class="shade"></div>', "cut", 2))
el.append(clip("cutF", a["foto"] - 0.05, a["afecta"] + 0.25, '<img id="imF" src="assets/img/p2.jpg" style="object-position:45% 40%"><div class="shade"></div>', "cut", 2))
el.append(clip("cutC", a["cabal1"] - 0.55, N1, '<img id="imC" src="assets/img/p3.jpg" style="object-position:96% 30%"><div class="shade"></div>', "cut", 2))
el.append(clip("cutV", a["va"] - 0.05, a["quien"] + 0.1, '<img id="imV" src="assets/img/p1.jpg" style="object-position:90% 40%"><div class="shade"></div>', "cut", 2))
el.append(clip("flash", 0, D, "", "", 3))
# hook
el.append(clip("hook", 0.0, 2.0, '<div id="hk1" class="kick">● POLÉMICA</div><div id="hk2" class="h">La foto de <span class="y">Lafaurie</span> y <span class="y">Cepeda</span></div><div id="hk3" class="s">Congreso de Fedegán</div>', "card", 4))
el.append(clip("bar", 2.0, SPEECH_END, '<div class="dot"></div><div class="t">EL TÍO <b>EFRA</b> · OPINIÓN</div>', "card", 4))
# convicciones vs conveniencias
el.append(clip("vs", a["conv"] - 0.05, a["foto"] - 0.1, '<div id="vs1" class="pill">CONVICCIONES</div><div id="vso" class="o">¿O?</div><div id="vs2" class="pill red">CONVENIENCIAS</div>', "card", 5))
el.append(clip("labF", a["foto"], a["afecta"] + 0.2, '<div id="laF" class="p">La polémica foto</div><div class="ref">Congreso de Fedegán</div>', "card lab", 5, 'style="top:820px" data-layout-allow-overlap'))
el.append(clip("labC", a["cabal1"] - 0.5, N1, '<div id="laC" class="p">¿Y la imagen de Cabal?</div>', "card lab", 5, 'style="top:1120px"'))
# news
el.append(clip("nlab", N1 + 0.05, N2E, '<div id="nl1" class="k">● LA REVELACIÓN</div><div id="nl2" class="sub">Lo que se dijo en la radio</div>', "card", 5))
el.append(clip("ni", a["ni"] - 0.03, a["va"] - 0.05, '<div id="nip" class="stamp">«NI PELIGRO»</div><div id="nic" class="chip">NO CONFÍO EN ELLA</div>', "card", 6, 'data-layout-allow-overlap'))
el.append(clip("ene", a["enemigo"] - 0.05, N2E, '<div id="enp" class="stamp">ENEMIGO POLÍTICO</div>', "card", 6))
el.append(clip("labV", a["va"], a["quien"] + 0.1, '<div id="laV" class="p">La foto con Cepeda</div>', "card lab", 5, 'style="top:1120px"'))
# coherence values
el.append(clip("val", a["integ"] - 0.05, a["partido"] - 0.2,
    '<div id="vt" class="vt">LO QUE RECLAMAMOS</div>'
    '<div id="v1" class="row"><div class="ic" id="i1">✔</div>INTEGRIDAD</div>'
    '<div id="v2" class="row"><div class="ic" id="i2">✔</div>TRANSPARENCIA</div>'
    '<div id="v3" class="row"><div class="ic" id="i3">✔</div>HONESTIDAD</div>', "card", 5))
el.append(clip("coq", a["coher"] - 0.05, a["integ"] - 0.1, '<div id="coqq" class="q">¿COHERENCIA?</div>', "card", 5))
el.append(clip("party", a["partido"] - 0.05, a["sera"] - 0.1, '<div id="pt1" class="k">NUEVO PARTIDO</div><div id="pt2" class="pp">REPUBLICANO</div>', "card", 5))
el.append(clip("dedos", a["sera"] - 0.05, a["cierre"] - 0.05, '<div id="dd" class="q">¿NOS QUIEREN METER LOS DEDOS A LA BOCA?</div>', "card", 5))
el.append(clip("coh2", a["cierre"] - 0.03, SPEECH_END, '<div id="ch1" class="big">COHERENCIA</div><div id="ch2" class="chip">MARÍA FERNANDA</div>', "card", 5))
el.append(clip("end", SPEECH_END, D, '<div id="eb" class="bgd"></div><div class="box"><div id="e1" class="a">¿Y TÚ QUÉ OPINAS?</div><div id="e2" class="b">COMENTA 👇</div><div id="e4" class="flag"><div style="flex:2;background:#FFD400"></div><div style="flex:1;background:#0038A8"></div><div style="flex:1;background:#E4002B"></div></div><div id="e5" class="cta">SÍGUEME Y COMPARTE</div><div id="e6" class="s">El Tío Efra</div></div>', "card", 7))
el.append(clip("prog", 0, D, "", "", 8))

J = []
def j(s): J.append(s)
j(f'tl.fromTo("#prog",{{scaleX:0}},{{scaleX:1,duration:{D},ease:"none"}},0);')
j('const cam=(t,s,d,e)=>tl.to("#vz",{scale:s,duration:d,ease:e||"power2.out"},t);')
flashes = [2.0, a["foto"] - 0.05, a["cabal1"] - 0.55, N1, a["va"] - 0.05, a["quien"] + 0.1, N2E, SPEECH_END]
j(f'const flash=t=>tl.fromTo("#flash",{{opacity:0}},{{opacity:.75,duration:.06,ease:"none",yoyo:true,repeat:1}},t-.06);[{",".join(f"{x:.3f}" for x in flashes)}].forEach(flash);')
j('const cut=(id,im,t,d,x0,x1)=>{tl.fromTo(id,{scale:1.35,rotation:-2},{scale:1,rotation:0,duration:.28,ease:"power3.out"},t);tl.fromTo(im,{scale:1.05,xPercent:x0},{scale:1.2,xPercent:x1,duration:d,ease:"none"},t);};')
j(f'cut("#cutH","#imH",0,2.0,0,-2);cut("#cutF","#imF",{a["foto"]-0.05:.3f},{a["afecta"]+0.3-a["foto"]:.3f},0,2);cut("#cutC","#imC",{a["cabal1"]-0.55:.3f},{N1-a["cabal1"]+0.55:.3f},0,-2);cut("#cutV","#imV",{a["va"]-0.05:.3f},{a["quien"]+0.15-a["va"]:.3f},2,-2);')
# hook: instant
j('tl.fromTo("#hk1",{x:-300,opacity:0},{x:0,opacity:1,duration:.18,ease:"power3.out"},0);')
j('tl.fromTo("#hk2",{scale:1.6,opacity:0},{scale:1,opacity:1,duration:.22,ease:"power4.out"},0.05);')
j('tl.fromTo("#hk3",{y:30,opacity:0},{y:0,opacity:1,duration:.2,ease:"power2.out"},0.3);')
j(f'tl.fromTo("#hook",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{at("boca"):.3f});')
j('tl.fromTo("#bar",{x:-60,opacity:0},{x:0,opacity:1,duration:.25,ease:"power2.out"},2.0);')
# camera on face sections
j('tl.fromTo("#vz",{scale:1.15},{scale:1.0,duration:.4,ease:"power3.out"},2.0);')
j(f'cam({a["poder"]:.3f},1.16,.22);cam({a["foto"]-0.05:.3f},1.0,.01);')
j(f'tl.set("#vz",{{scale:1.0}},{N1:.3f});cam({N1:.3f},1.12,{N2E-N1:.3f},"none");')
j(f'tl.set("#vz",{{scale:1.12}},{N2E:.3f});cam({N2E:.3f},1.0,.35);cam({a["coher"]:.3f},1.14,.22);cam({a["integ"]:.3f},1.02,.35,"power2.inOut");cam({a["viendo"]:.3f},1.18,.22);')
j(f'cam({a["partido"]:.3f},1.04,.3,"power2.inOut");cam({a["sera"]:.3f},1.12,.22);cam({a["boca"]:.3f},1.24,.2);cam({a["cierre"]:.3f},1.06,.3,"power2.inOut");cam({a["mucha"]:.3f},1.2,.22);')
# vs
j(f'tl.fromTo("#vs1",{{x:-700}},{{x:0,duration:.25,ease:"power3.out"}},{a["conv"]:.3f});')
j(f'tl.fromTo("#vso",{{scale:0}},{{scale:1,duration:.2,ease:"back.out(3)"}},{a["conven"]-0.2:.3f});')
j(f'tl.fromTo("#vs2",{{x:700}},{{x:0,duration:.25,ease:"power3.out"}},{a["conven"]:.3f});')
j(f'tl.fromTo("#laF",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{a["foto"]+0.05:.3f});')
j(f'tl.fromTo("#laC",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{a["cabal1"]-0.45:.3f});')
j(f'tl.fromTo("#nl1",{{x:-500}},{{x:0,duration:.28,ease:"power3.out"}},{N1+0.05:.3f});tl.fromTo("#nl2",{{x:-500}},{{x:0,duration:.28,ease:"power3.out"}},{N1+0.15:.3f});')
j(f'tl.fromTo("#nip",{{xPercent:-50,scale:3,rotation:-14,opacity:0}},{{xPercent:-50,scale:1,rotation:-6,opacity:1,duration:.2,ease:"power4.in"}},{a["ni"]-0.03:.3f});')
j(f'tl.fromTo("#ni",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{a["ni"]+0.17:.3f});')
j(f'tl.fromTo("#nic",{{xPercent:-50,y:40,opacity:0}},{{xPercent:-50,y:0,opacity:1,duration:.22,ease:"power3.out"}},{a["confio"]-0.25:.3f});')
j(f'tl.fromTo("#laV",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"}},{a["va"]+0.05:.3f});')
j(f'tl.fromTo("#enp",{{xPercent:-50,scale:3,rotation:10,opacity:0}},{{xPercent:-50,scale:1,rotation:4,opacity:1,duration:.2,ease:"power4.in"}},{a["enemigo"]-0.05:.3f});')
j(f'tl.fromTo("#coqq",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"back.out(2)"}},{a["coher"]-0.05:.3f});')
j(f'tl.fromTo("#vt",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:.2}},{a["integ"]-0.05:.3f});')
for k, key in ((1, "integ"), (2, "transp"), (3, "hon")):
    j(f'tl.fromTo("#v{k}",{{x:-900}},{{x:0,duration:.25,ease:"power3.out"}},{a[key]-0.05:.3f});')
for k in (1, 2, 3):
    t = a["viendo"] - 0.35 + 0.1 * k
    j(f'tl.to("#i{k}",{{backgroundColor:"#E4002B",duration:.08}},{t:.3f});tl.set("#i{k}",{{textContent:"✖"}},{t:.3f});tl.to("#v{k}",{{color:"#FF9C9C",duration:.1}},{t:.3f});')
j(f'tl.fromTo("#val",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{a["viendo"]:.3f});')
j(f'tl.fromTo("#pt1",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.22}},{a["partido"]-0.05:.3f});tl.fromTo("#pt2",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.in"}},{a["repub"]-0.05:.3f});')
j(f'tl.fromTo("#dd",{{scale:.5,rotation:-4,opacity:0}},{{scale:1,rotation:-2,opacity:1,duration:.22,ease:"back.out(2)"}},{a["sera"]-0.05:.3f});tl.fromTo("#dedos",{{x:0}},{{x:12,duration:.035,yoyo:true,repeat:5,ease:"none"}},{a["boca"]:.3f});')
j(f'tl.fromTo("#ch1",{{scale:2.2,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.in"}},{a["cierre"]-0.03:.3f});tl.fromTo("#ch2",{{xPercent:-50,y:40,opacity:0}},{{xPercent:-50,y:0,opacity:1,duration:.22}},{a["cierre"]+0.5:.3f});')
j(f'tl.fromTo("#ch1",{{scale:1}},{{scale:1.12,duration:.2,yoyo:true,repeat:1,ease:"power2.out"}},{a["mucha"]:.3f});')
j(f'tl.fromTo("#eb",{{opacity:0}},{{opacity:1,duration:.25}},{SPEECH_END:.3f});')
j(f'["#e1","#e2","#e4","#e5","#e6"].forEach((s,i)=>tl.fromTo(s,{{y:60,opacity:0}},{{y:0,opacity:1,duration:.28,ease:"power3.out"}},{SPEECH_END+0.08:.3f}+i*.12));')
j(f'tl.fromTo("#e5",{{scale:1}},{{scale:1.07,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},{SPEECH_END+0.9:.3f});')

import os
css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "style3.css")).read()
page = f'''<!doctype html><html><head><meta charset="utf-8"><script src="assets/vendor/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920" data-fps="30">
<div id="vz"><video id="bg" class="clip" src="assets/cut.mp4" playsinline data-has-audio="true" data-start="0" data-duration="{D}" data-track-index="1"></video></div>
{chr(10).join(el)}
{chr(10).join(cap_html)}
</div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
{chr(10).join(J)}
{chr(10).join(cap_js)}
window.__timelines["main"]=tl;</script></body></html>'''
open(f"{W}/public/index.html", "w").write(page)
cues = dict(D=D, end_t=SPEECH_END, build_t=N1,
    whoosh=[x - 0.08 for x in flashes[1:]] + [a["integ"] - 0.1, a["partido"] - 0.1],
    riser=[N1 - 1.0, SPEECH_END - 1.0],
    hit=[0.0, a["ni"] - 0.03, a["enemigo"] - 0.05, a["boca"], SPEECH_END],
    pop=[a["foto"] + 0.05, a["cabal1"] - 0.45, a["va"] + 0.05, a["coher"] - 0.05, a["conven"] - 0.2, SPEECH_END + 0.56],
    swipe=[2.0, a["conv"], a["conven"], N1 + 0.05, a["confio"] - 0.25, a["integ"] - 0.05, a["transp"] - 0.05, a["hon"] - 0.05, a["partido"] - 0.05, SPEECH_END + 0.2],
    thump=[a["poder"], a["coher"], a["viendo"], a["repub"] - 0.05, a["sera"], a["cierre"], a["mucha"]],
    buzz=[a["viendo"] - 0.25])
json.dump(cues, open(f"{W}/cues.json", "w"))
print("D", D, "captions", len(groups))
