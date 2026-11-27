import json, sys, html
W = sys.argv[1]  # project dir (contains words.json and public/)
D = 35.8
words = json.load(open(f"{W}/words2.json"))
fix = {"hayan": "hallan", "como": "cómo", "petro": "Petro", "malorientes": "malolientes", "Abelardo.": "Abelardo,"}
for w in words:
    w["text"] = fix.get(w["text"], w["text"])
# "lo que es es y punto" -> punctuation
for i, w in enumerate(words):
    if w["text"] == "es" and i + 1 < len(words) and words[i + 1]["text"] == "es":
        w["text"] = "es,"
    if w["text"] == "es" and i > 0 and words[i - 1]["text"] == "es,":
        w["text"] = "es."
    if w["text"] == "punto":
        w["text"] = "punto."

# group captions: max 3 words, break on punctuation or gap > 0.45 s
groups, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    nxt_len = sum(len(x["text"])+1 for x in cur) + (len(nxt["text"]) if nxt else 0)
    brk = (len(cur) >= 3 or nxt_len > 16 or w["text"][-1] in ",.!?" or nxt is None or nxt["start"] - w["end"] > 0.45)
    if brk:
        groups.append(cur); cur = []

cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    st = g[0]["start"] - 0.05
    nxt_st = groups[gi + 1][0]["start"] - 0.05 if gi + 1 < len(groups) else 32.3
    en = min(nxt_st, g[-1]["end"] + 0.6)
    if gi == len(groups) - 1:
        en = min(en, 32.3)
    spans = "".join(
        f'<span class="w" id="w{gi}_{k}">{html.escape(x["text"].upper())}</span> ' for k, x in enumerate(g))
    cap_html.append(
        f'<div id="cap{gi}" class="clip cap" data-start="{st:.3f}" data-duration="{en - st:.3f}" data-track-index="9">'
        f'<div class="capin" id="ci{gi}">{spans}</div></div>')
    cap_js.append(f'tl.fromTo("#ci{gi}",{{scale:.82,y:24,opacity:0}},{{scale:1,y:0,opacity:1,duration:.16,ease:"back.out(2)"}},{st:.3f});')
    for k, x in enumerate(g):
        cap_js.append(f'tl.fromTo("#w{gi}_{k}",{{color:"#ffffff",scale:1}},{{color:"#FFD400",scale:1.08,duration:.08}},{x["start"]:.3f});')
        if k < len(g) - 1:
            cap_js.append(f'tl.to("#w{gi}_{k}",{{color:"#ffffff",scale:1,duration:.08}},{g[k+1]["start"]:.3f});')

tpl = open(f"{W}/../template.html").read()
out = tpl.replace("%%CAPS%%", "\n".join(cap_html)).replace("%%CAPJS%%", "\n".join(cap_js)).replace("%%D%%", str(D))
open(f"{W}/public/index.html", "w").write(out)
print(len(groups), "caption groups")
