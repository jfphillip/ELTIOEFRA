#!/usr/bin/env python3
"""Free-license images from Wikimedia Commons, with licence and author recorded for every file.

usage:
  commons.py buscar "Casa de Nariño" [--n 8]          list candidates: title, size, licence, author
  commons.py bajar "File:Casa de Nariño.jpg" OUT.jpg [--ancho 1280]   (standard widths: 960, 1280, 1920)
                                                       download a scaled copy + OUT.jpg.json (licence, author, page)
Only licences that allow commercial reuse are accepted (CC0, public domain, CC BY, CC BY-SA). CC BY/BY-SA need
attribution: put it in the video description (créditos) — the .json keeps it.
Needs hosts commons.wikimedia.org, upload.wikimedia.org and thumb.wikimedia.org in the environment network (2026-12-02).
"""
import json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "ShortVideoEditTool/1.1 (image licence lookup; python-urllib) ", "Api-User-Agent": "ShortVideoEditTool/1.1"}
OK = re.compile(r"^(cc0|public domain|pd|cc by(-sa)? [\d.]+|cc by(-sa)?)", re.I)


_last = [0.0]
MIN_GAP = 4.0   # s between requests: back-to-back downloads hit 429 and sat in backoff for minutes (2026-12-05)


def fetch(url, tries=5):
    """GET with throttling + backoff: Wikimedia answers 429 to bursts."""
    for k in range(tries):
        wait = _last[0] + MIN_GAP - time.time()
        if wait > 0: time.sleep(wait)
        _last[0] = time.time()
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == tries - 1: raise
            time.sleep(int(e.headers.get("Retry-After", 0) or 0) or 3 * 2 ** k)


def api(**p):
    p.update(format="json", formatversion=2, maxlag=5)
    return json.loads(fetch(API + "?" + urllib.parse.urlencode(p)))


def strip(h):
    return re.sub(r"<[^>]+>", "", h or "").strip()


def info(titles, width=1600):
    d = api(action="query", titles="|".join(titles), prop="imageinfo", iiprop="url|size|extmetadata|mime", iiurlwidth=width)
    out = []
    for pg in d["query"]["pages"]:
        if "imageinfo" not in pg: continue
        ii = pg["imageinfo"][0]; m = ii.get("extmetadata", {})
        lic = strip(m.get("LicenseShortName", {}).get("value"))
        out.append(dict(title=pg["title"], w=ii["width"], h=ii["height"], mime=ii["mime"], licencia=lic,
                        autor=strip(m.get("Artist", {}).get("value"))[:120], pagina=ii["descriptionurl"],
                        url=ii.get("thumburl") or ii["url"], reutilizable=bool(OK.match(lic))))
    return out


def buscar(q, n=8):
    d = api(action="query", list="search", srsearch=q, srnamespace=6, srlimit=n * 2)
    titles = [r["title"] for r in d["query"]["search"] if re.search(r"\.(jpe?g|png|webp)$", r["title"], re.I)][:n]
    return info(titles) if titles else []


def bajar(title, out, width=1280):
    i = info([title], width)
    if not i: raise SystemExit(f"no existe: {title}")
    i = i[0]
    if not i["reutilizable"]: raise SystemExit(f"licencia no apta para uso comercial: {i['licencia']}")
    # Wikimedia answers 429 to original downloads and asks for thumbnails in standard widths (thumb.wikimedia.org)
    with tempfile.NamedTemporaryFile(suffix=os.path.splitext(i["url"])[1]) as tmp:
        tmp.write(fetch(i["url"])); tmp.flush()
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp.name, "-vf", f"scale='min({width},iw)':-2",
                        "-q:v", "2", "-frames:v", "1", out], check=True)
    json.dump(i, open(out + ".json", "w"), ensure_ascii=False, indent=1)
    print(f"OK {out} ← {i['title']} | {i['licencia']} | {i['autor']}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "buscar":
        n = int(a[a.index("--n") + 1]) if "--n" in a else 8
        for r in buscar(a[1], n):
            print(f"{'✔' if r['reutilizable'] else '✖'} {r['title']} | {r['w']}x{r['h']} | {r['licencia']} | {r['autor'][:50]}")
    elif len(a) >= 3 and a[0] == "bajar":
        bajar(a[1], a[2], int(a[a.index("--ancho") + 1]) if "--ancho" in a else 1280)
    else:
        print(__doc__)
