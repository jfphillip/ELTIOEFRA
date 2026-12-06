"""Tests for kb.py, qa.py and mezcla.py with synthetic media (ffmpeg lavfi). Run:
python3 -m unittest discover herramientas/tests
"""
import json, os, subprocess, sys, tempfile, unittest

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(H)


def sh(*cmd):
    return subprocess.run(list(cmd), capture_output=True, text=True)


def make_video(path, dur=6, black=None, silence=None):
    """1080x1920 30 fps test video with a 440 Hz tone; optional black window and silent window (start, end)."""
    vf = "format=yuv420p"
    if black: vf = f"drawbox=x=0:y=0:w=iw:h=ih:color=black:t=fill:enable='between(t,{black[0]},{black[1]})'," + vf
    af = "volume=0.3"
    if silence: af = f"volume=enable='between(t,{silence[0]},{silence[1]})':volume=0," + af
    r = sh("ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"testsrc2=s=1080x1920:r=30:d={dur}", "-f", "lavfi",
           "-i", f"sine=f=440:d={dur}", "-vf", vf, "-af", af, "-c:v", "libx264", "-preset", "ultrafast",
           "-c:a", "aac", "-shortest", path)
    assert r.returncode == 0, r.stderr


class KB(unittest.TestCase):
    def test_validar_sin_errores(self):
        r = sh(sys.executable, os.path.join(H, "kb.py"), "validar")
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_buscar_encuentra_regla_conocida(self):
        r = sh(sys.executable, os.path.join(H, "kb.py"), "buscar", "true", "peak")
        self.assertIn("errores-tecnicos.md", r.stdout)

    def test_cada_skill_tiene_frontmatter(self):
        base = os.path.join(ROOT, ".claude", "skills")
        names = sorted(os.listdir(base))
        for n in ["research", "ideas", "edit", "critique", "learn", "benchmark", "experiment", "analytics", "evolve", "audit"]:
            self.assertIn(n, names)
            txt = open(os.path.join(base, n, "SKILL.md"), encoding="utf-8").read()
            self.assertTrue(txt.startswith("---\nname: " + n + "\ndescription: "), n)


class QA(unittest.TestCase):
    def test_video_limpio_pasa_y_detecta_negro_y_pausa(self):
        with tempfile.TemporaryDirectory() as d:
            ok, bad = os.path.join(d, "ok.mp4"), os.path.join(d, "bad.mp4")
            make_video(ok); make_video(bad, black=(2, 3), silence=(3.5, 4.5))
            r = sh(sys.executable, os.path.join(H, "qa.py"), ok, "--out", os.path.join(d, "o1"))
            rep = json.load(open(os.path.join(d, "o1", "QA.json")))
            self.assertEqual(rep["black"], [])
            r = sh(sys.executable, os.path.join(H, "qa.py"), bad, "--voz", bad, "--out", os.path.join(d, "o2"))
            rep = json.load(open(os.path.join(d, "o2", "QA.json")))
            self.assertEqual(r.returncode, 1)               # black frames are a FAIL
            self.assertTrue(rep["black"])
            self.assertTrue(any(0.8 < e - s < 1.2 for s, e in rep["voice_pauses"]), rep["voice_pauses"])

    def test_subtitulos_cero_y_solape(self):
        with tempfile.TemporaryDirectory() as d:
            v = os.path.join(d, "v.mp4"); make_video(v, dur=3)
            idx = os.path.join(d, "index.html")
            open(idx, "w").write('<div id="cap0" class="clip cap" data-start="0.0" data-duration="1.0"></div>'
                                 '<div id="cap1" class="clip cap" data-start="0.8" data-duration="0.5"></div>'
                                 '<div id="cap2" class="clip cap" data-start="2.0" data-duration="0.000"></div>')
            r = sh(sys.executable, os.path.join(H, "qa.py"), v, "--index", idx, "--out", d)
            rep = json.load(open(os.path.join(d, "QA.json")))
            self.assertEqual(rep["captions"]["zero"], ["cap2"])
            self.assertEqual(rep["captions"]["overlaps"], [["cap0", "cap1"]])
            self.assertEqual(r.returncode, 1)


class Mezcla(unittest.TestCase):
    def test_true_peak_bajo_menos_uno(self):
        with tempfile.TemporaryDirectory() as d:
            v = os.path.join(d, "r.mp4"); make_video(v, dur=5)
            for name, f in (("m.wav", 110), ("s.wav", 2000)):
                sh("ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"sine=f={f}:d=5", "-ac", "2", "-ar", "48000", os.path.join(d, name))
            r = sh(sys.executable, os.path.join(H, "mezcla.py"), v, os.path.join(d, "m.wav"), os.path.join(d, "s.wav"), os.path.join(d, "o.mp4"))
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            tp = float(r.stdout.strip().splitlines()[-1].split("true peak")[1].split()[0])
            self.assertLessEqual(tp, -1.0)


class Biblioteca(unittest.TestCase):
    def test_sfx_biblioteca_coloca_los_efectos(self):
        lib = "/opt/video-tools/hyperframes/skills/media-use/audio/assets/sfx"
        if not os.path.isdir(lib): self.skipTest("biblioteca no instalada")
        with tempfile.TemporaryDirectory() as d:
            json.dump({"D": 4.0, "end_t": 3.0, "hit": [1.0], "pop": [2.5]}, open(os.path.join(d, "cues.json"), "w"))
            r = sh(sys.executable, os.path.join(H, "sfx_biblioteca.py"), d, os.path.join(d, "cues.json"))
            self.assertEqual(r.returncode, 0, r.stderr); self.assertIn("2 sonidos", r.stdout)
            out = sh("ffmpeg", "-v", "error", "-i", os.path.join(d, "sfx.wav"), "-af", "silencedetect=n=-50dB:d=0.5", "-f", "null", "-").stderr
            s = sh("ffmpeg", "-i", os.path.join(d, "sfx.wav"), "-af", "silencedetect=n=-50dB:d=0.5", "-f", "null", "-").stderr
            starts = [float(x) for x in __import__("re").findall(r"silence_end: ([\d.]+)", s)]
            self.assertTrue(any(abs(t - 1.0) < 0.05 for t in starts), starts)   # the hit lands on its cue


class Musica(unittest.TestCase):
    def test_video_corto_y_modo_mayor(self):
        # 2026-12-06: a 19 s video crashed audio_synth (last bar shorter than its fade-in)
        with tempfile.TemporaryDirectory() as d:
            json.dump({"D": 6.0, "end_t": 4.0, "build_t": 2.0, "modo": "mayor", "hit": [0.0]}, open(os.path.join(d, "c.json"), "w"))
            r = sh(sys.executable, os.path.join(H, "audio_synth.py"), d, os.path.join(d, "c.json"))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(os.path.getsize(os.path.join(d, "music.wav")) > 100000)


class HFBase(unittest.TestCase):
    def test_pagina_y_cues(self):
        sys.path.insert(0, H)
        from hf_base import Video
        with tempfile.TemporaryDirectory() as d:
            json.dump([{"text": "Hola", "start": 0.0, "end": 0.4}, {"text": "porque", "start": 0.5, "end": 0.5},
                       {"text": "mundo.", "start": 0.5, "end": 0.9}], open(os.path.join(d, "words.json"), "w"))
            json.dump({"x": [0.0, 1.0]}, open(os.path.join(d, "sections.json"), "w"))
            v = Video(d); v.cutaway("c1", 0.1, 0.8, "p.jpg"); v.cam(0.5, 1.2); v.write()
            html_ = open(os.path.join(d, "public", "index.html")).read()
            cues = json.load(open(os.path.join(d, "cues.json")))
            self.assertIn('window.__timelines["main"]', html_)
            self.assertNotIn('data-duration="0.000"', html_)           # zero-length word repaired
            self.assertEqual(len(cues["whoosh"]), 2); self.assertEqual(cues["thump"], [0.5])
            self.assertEqual(cues["D"], 4.0)


if __name__ == "__main__":
    unittest.main()
