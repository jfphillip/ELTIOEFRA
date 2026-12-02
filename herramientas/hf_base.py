"""Shared building blocks for a HyperFrames video page in the Tío Efra style (extracted from build3.py, 2026-11-30).

A project script does:
    from hf_base import Video
    v = Video(W, fixes={"salto": "saldo"}, end_card=3.0)
    t = v.at("soldado")                       # anchor: start of a word in the cut timeline
    v.cutaway("cutA", t0, t1, "p1.jpg", pos="50% 40%")
    v.el(v.clip("lab", t0, t1, '<div id="la" class="p">TEXTO</div>', "card lab"))
    v.js('tl.fromTo("#la",{scale:.4,opacity:0},{scale:1,opacity:1,duration:.25,ease:"back.out(2.2)"},%.3f);' % t0)
    v.sfx("pop", t0)
    v.write()                                 # public/index.html + cues.json
"""
import html, json, os, re, unicodedata

STYLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "style3.css")


def norm(s):
    return re.sub(r"[^a-zñ]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())


class Video:
    def __init__(self, W, fixes=None, end_card=3.0, extra_css=""):
        self.W = W
        self.words = json.load(open(f"{W}/words.json"))
        self.secs = json.load(open(f"{W}/sections.json"))
        self.speech_end = max(v[1] for v in self.secs.values())
        self.D = round(self.speech_end + end_card, 2)
        self.extra_css = extra_css
        fixes = fixes or {}
        for w in self.words:
            w["text"] = fixes.get(w["text"], w["text"])
        # zero-length words from Whisper → room before the next word (else a caption gets duration 0 and sticks)
        for i, w in enumerate(self.words):
            if w["end"] - w["start"] < 0.06:
                prev_end = self.words[i - 1]["end"] if i else 0.0
                w["start"] = max(prev_end, w["start"] - 0.2)
                w["end"] = max(w["end"], w["start"] + 0.1)
        self.els, self.J, self.cues = [], [], {}
        self.flashes = []

    # ---------- timing ----------
    def at(self, word, after=0.0):
        for w in self.words:
            if w["start"] >= after - 1e-6 and norm(w["text"]) == norm(word):
                return round(w["start"], 3)
        raise SystemExit(f"anchor not found: {word} after {after}")

    def end_of(self, word, after=0.0):
        for w in self.words:
            if w["start"] >= after - 1e-6 and norm(w["text"]) == norm(word):
                return round(w["end"], 3)
        raise SystemExit(f"anchor not found: {word} after {after}")

    # ---------- elements ----------
    @staticmethod
    def clip(id_, t0, t1, inner, cls="card", track=5, extra=""):
        return f'<div id="{id_}" class="clip {cls}" data-start="{t0:.3f}" data-duration="{t1 - t0:.3f}" data-track-index="{track}" {extra}>{inner}</div>'

    def el(self, html_):
        self.els.append(html_)

    def js(self, s):
        self.J.append(s)

    def sfx(self, kind, t):
        self.cues.setdefault(kind, []).append(round(t, 3))

    def flash(self, t):
        self.flashes.append(t); self.sfx("whoosh", t - 0.08)

    def cutaway(self, id_, t0, t1, img, pos="50% 50%", x0=0, x1=-2):
        """Full-frame photo with whip-zoom in + Ken Burns, flash and whoosh at both edges."""
        self.el(self.clip(id_, t0, t1, f'<img id="im{id_}" src="assets/img/{img}" style="object-position:{pos}"><div class="shade"></div>', "cut", 2))
        self.js(f'cut("#{id_}","#im{id_}",{t0:.3f},{t1 - t0:.3f},{x0},{x1});')
        self.flash(t0); self.flash(t1)

    def cam(self, t, scale, dur=0.22, ease="power2.out"):
        self.js(f'cam({t:.3f},{scale},{dur},"{ease}");')
        if scale > 1.05 and dur <= 0.3: self.sfx("thump", t)

    # ---------- captions ----------
    def _captions(self, skip=()):
        """skip: [(t0, t1)] windows where big on-screen words already say what is spoken (no duplicate captions)."""
        words = [w for w in self.words if not any(a - 1e-3 <= w["start"] < b for a, b in skip)]
        groups, cur = [], []
        for i, w in enumerate(words):
            cur.append(w); nxt = words[i + 1] if i + 1 < len(words) else None
            nl = sum(len(x["text"]) + 1 for x in cur) + (len(nxt["text"]) if nxt else 0)
            if len(cur) >= 3 or nl > 16 or w["text"][-1] in ",.!?" or nxt is None or nxt["start"] - w["end"] > 0.45:
                groups.append(cur); cur = []
        H, J = [], []
        for gi, g in enumerate(groups):
            st = max(0.0, g[0]["start"] - 0.04)
            nst = groups[gi + 1][0]["start"] - 0.04 if gi + 1 < len(groups) else self.speech_end
            nst = min([nst] + [a for a, b in skip if a > g[-1]["start"]])
            en = max(min(nst, g[-1]["end"] + 0.5, self.speech_end), st + 0.15)
            spans = "".join(f'<span class="w" id="w{gi}_{k}">{html.escape(x["text"].upper())}</span>' for k, x in enumerate(g))
            H.append(f'<div id="cap{gi}" class="clip cap" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="9"><div class="capin" id="ci{gi}">{spans}</div></div>')
            J.append(f'tl.fromTo("#ci{gi}",{{scale:.8,y:22,opacity:0}},{{scale:1,y:0,opacity:1,duration:.14,ease:"back.out(2)"}},{st:.3f});')
            for k, x in enumerate(g):
                J.append(f'tl.fromTo("#w{gi}_{k}",{{color:"#ffffff",scale:1}},{{color:"#FFD400",scale:1.08,duration:.07}},{x["start"]:.3f});')
                if k < len(g) - 1:
                    J.append(f'tl.to("#w{gi}_{k}",{{color:"#ffffff",scale:1,duration:.07}},{g[k + 1]["start"]:.3f});')
        return H, J, len(groups)

    # ---------- output ----------
    def write(self, build_t=None, no_caps=()):
        D, SE = self.D, self.speech_end
        caps, capjs, n = self._captions(no_caps)
        base_js = [
            f'tl.fromTo("#prog",{{scaleX:0}},{{scaleX:1,duration:{D},ease:"none"}},0);',
            'const cam=(t,s,d,e)=>tl.to("#vz",{scale:s,duration:d,ease:e||"power2.out"},t);',
            f'const flash=t=>tl.fromTo("#flash",{{opacity:0}},{{opacity:.75,duration:.06,ease:"none",yoyo:true,repeat:1}},t-.06);[{",".join(f"{x:.3f}" for x in sorted(set(self.flashes)))}].forEach(flash);',
            'const cut=(id,im,t,d,x0,x1)=>{tl.fromTo(id,{scale:1.35,rotation:-2},{scale:1,rotation:0,duration:.28,ease:"power3.out"},t);tl.fromTo(im,{scale:1.05,xPercent:x0},{scale:1.2,xPercent:x1,duration:d,ease:"none"},t);};',
        ]
        css = open(STYLE).read() + self.extra_css
        els = self.els + [self.clip("flash", 0, D, "", "", 3), self.clip("prog", 0, D, "", "", 8)]
        page = f'''<!doctype html><html><head><meta charset="utf-8"><script src="assets/vendor/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920" data-fps="30">
<div id="vz"><video id="bg" class="clip" src="assets/cut.mp4" playsinline data-has-audio="true" data-start="0" data-duration="{D}" data-track-index="1"></video></div>
{chr(10).join(els)}
{chr(10).join(caps)}
</div>
<script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});
{chr(10).join(base_js + self.J + capjs)}
window.__timelines["main"]=tl;</script></body></html>'''
        os.makedirs(f"{self.W}/public", exist_ok=True)
        open(f"{self.W}/public/index.html", "w").write(page)
        cues = dict(D=D, end_t=SE, build_t=build_t if build_t is not None else SE / 2, **self.cues)
        json.dump(cues, open(f"{self.W}/cues.json", "w"))
        print("D", D, "captions", n, "cues", {k: len(v) for k, v in self.cues.items()})
