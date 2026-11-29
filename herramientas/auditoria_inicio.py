#!/usr/bin/env python3
"""Automatic /audit at the start of every session (SessionStart hook). Prints a short report that Claude reads.
Never fails the session: always exits 0. Runs in ~10-20 s."""
import glob, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
lines = ["[AUDITORÍA AUTOMÁTICA DE INICIO — El Tío Efra]"]


def run(cmd, t=120):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=t)
        return p.returncode, (p.stdout + p.stderr).strip()
    except Exception as e:  # noqa
        return 1, str(e)


# 1. tools
tools = []
for name, cmd in (("ffmpeg", ["ffmpeg", "-version"]), ("hyperframes", ["hyperframes", "--version"]), ("yt-dlp", ["yt-dlp", "--version"])):
    ok = shutil.which(cmd[0]) and run(cmd, 30)[0] == 0
    tools.append(f"{name} {'OK' if ok else 'FALTA'}")
ok_fw = run([sys.executable, "-c", "import faster_whisper"], 60)[0] == 0
cache = os.path.isdir(os.path.expanduser("~/.cache/huggingface/hub/models--Systran--faster-whisper-medium"))
tools.append(f"whisper {'OK' if ok_fw else 'FALTA (pip install faster-whisper)'}{'' if cache else ' (modelo sin descargar: HF_HUB_DISABLE_XET=1 la primera vez)'}")
lines.append("Herramientas: " + ", ".join(tools))

# 2. knowledge base + tests
rc, out = run([sys.executable, "herramientas/kb.py", "validar"])
lines.append("Conocimiento: " + (out.splitlines()[-1] if out else "?") + ("" if rc == 0 else " → corregir antes de seguir"))
rc, out = run([sys.executable, "-m", "unittest", "discover", "herramientas/tests"], 300)
m = re.search(r"Ran (\d+) tests", out)
lines.append(f"Tests: {'OK' if rc == 0 else 'FALLAN'} ({m.group(1) if m else '?'} tests)" + ("" if rc == 0 else " → revisar herramientas/tests"))

# 3. open work
open_p = [os.path.basename(p) for p in glob.glob("learning/project-reviews/*.md") if "abierto" in open(p, encoding="utf-8").read().lower()]
if open_p: lines.append("Proyectos abiertos: " + ", ".join(open_p))
exp = open("learning/experiments/experimentos.md", encoding="utf-8").read() if os.path.exists("learning/experiments/experimentos.md") else ""
pend = re.findall(r"\| (E\d+) \|[^\n]*\| (?:abierto|pendiente)[^\n]*\|", exp)
if pend: lines.append("Experimentos pendientes de aplicar en el próximo video: " + ", ".join(pend))
noqa = [d for d in sorted(glob.glob("20*-*/")) if glob.glob(d + "*.mp4") and not os.path.exists(d + "QA.md")]
if noqa: lines.append("Entregas sin QA.md: " + ", ".join(d.rstrip("/") for d in noqa))
rows = sum(1 for _ in open("learning/performance-metrics/metricas.csv")) - 1 if os.path.exists("learning/performance-metrics/metricas.csv") else 0
lines.append(f"Métricas reales registradas: {rows} publicaciones" + (" (pedir estadísticas al usuario cuando sea oportuno)" if rows == 0 else ""))
lines.append("Recordatorio: los comandos se ejecutan solos según CLAUDE.md (sección 'Automático'); el usuario no tiene que escribirlos.")
print("\n".join(lines))
sys.exit(0)
