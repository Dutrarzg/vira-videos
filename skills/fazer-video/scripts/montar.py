# Renderiza um vídeo da skill felipelucascomia-animacao-2d a partir de <pasta>/video.py + timing.json + narracao.mp3
# Uso:  python montar.py <pasta> qc      -> <pasta>/qc.jpg (contact sheet, 1 quadro por cena)
#       python montar.py <pasta> full    -> <pasta>/<nome-da-pasta>.mp4 (vídeo + narração + efeitos)
# video.py precisa definir  def shots(): return [Shot(...), ...]  usando o kit do money_explainer (parte 0).
import importlib.util, math, os, subprocess, sys, tempfile, wave
from collections import Counter

ANIM = os.path.join(os.path.expanduser("~"), ".claude", "skills", "felipelucascomia-animacao-2d")
pasta = os.path.abspath(sys.argv[1]); modo = sys.argv[2]
os.environ["TIMING"] = os.path.join(pasta, "timing.json")
sys.path[:0] = [os.path.join(ANIM, "scripts"), os.path.join(ANIM, "examples")]

spec = importlib.util.spec_from_file_location("video", os.path.join(pasta, "video.py"))
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
import money_explainer as ME
import numpy as np

shots = V.shots()
dur = ME.TIM[0][-1]["t1"]
W, H = getattr(V, "OUT", (ME.W, ME.H))
RENDER = getattr(V, "render", ME.render)

if modo == "qc":
    from PIL import Image
    fr = float(sys.argv[3]) if len(sys.argv) > 3 else 0.75
    ts = [s.t0 + (s.t1 - s.t0) * fr for s in shots]
    ims = RENDER(shots, dur, None, ts)
    tw, th = (480, 270) if W > H else ((360, 640) if len(ims) <= 20 else (225, 400))
    cols = 4 if W > H else (5 if len(ims) <= 20 else 8); rows = math.ceil(len(ims) / cols)
    sheet = Image.new("RGB", (cols * tw, rows * th))
    tmp = os.path.join(tempfile.mkdtemp(), "q.png")
    for i, s in enumerate(ims):
        s.write_to_png(tmp); im = Image.open(tmp).convert("RGB").resize((tw, th))
        sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
    sheet.save(os.path.join(pasta, "qc.jpg"), quality=85)
    print("OK qc.jpg", len(ims), "cenas")
    sys.exit()

# ---------- vídeo mudo
mudo = os.path.join(pasta, "_video_mudo.mp4")
RENDER(shots, dur, mudo)

# ---------- efeitos sonoros a partir das cenas
SR = 44100; events = []
NOMES = {"tag": ("pop", 2), "stamp": ("thud", 2), "icon": ("pop", 2), "bigword": ("boom", 2), "caption": ("swish", 2),
         "card": ("paper", 2), "counter": ("coins", 2), "arrow_label": ("swish", 2)}
for i, sh in enumerate(shots):
    if i > 0 and getattr(sh, "whoosh", True): events.append((sh.t0 - 0.15, "whoosh"))
    if not sh.ov: continue
    t0 = sh.t0; saved = {}
    mods = [V, ME]
    def mk(kind, idx):
        def f(*a, **k):
            if len(a) > idx: events.append((t0 + a[idx], kind))
        return f
    def sp(c, lt, ch, a, b, txt, **k):
        events.append((t0 + a, "pop")); n = min(len(txt), 40); d = min(1.2, (b - a) * 0.4)
        for j in range(0, n, 3): events.append((t0 + a + 0.1 + d * j / n, "tick"))
    for m in mods:
        for n, (kind, idx) in NOMES.items():
            if hasattr(m, n): saved[(m, n)] = getattr(m, n); setattr(m, n, mk(kind, idx))
        if hasattr(m, "speech"): saved[(m, "speech")] = m.speech; m.speech = sp
    import cairo
    try: sh.ov(cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 4, 4)), 1e6)
    except Exception as e: print("aviso sfx cena", i, e)
    for (m, n), v in saved.items(): setattr(m, n, v)

rng = np.random.default_rng(1)
def env(n, a=0.003, dec=8): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t * dec)
def snd(kind):
    if kind == "pop":
        n = int(.12*SR); t = np.arange(n)/SR; f = 900*np.exp(-t*25)+300; return 0.5*np.sin(2*np.pi*np.cumsum(f)/SR)*env(n, 0.002, 30)
    if kind == "whoosh":
        n = int(.5*SR); x = rng.standard_normal(n); t = np.arange(n)/SR
        y = np.convolve(x, np.ones(30)/30, "same"); e = np.sin(np.pi*t/0.5)**2; return 0.35*y*e/np.abs(y).max()
    if kind == "swish":
        n = int(.28*SR); x = rng.standard_normal(n); y = x-np.convolve(x, np.ones(8)/8, "same"); t = np.arange(n)/SR; return 0.12*y*np.sin(np.pi*t/0.28)**2
    if kind == "thud":
        n = int(.35*SR); t = np.arange(n)/SR; f = 140*np.exp(-t*12)+50
        return 0.9*np.sin(2*np.pi*np.cumsum(f)/SR)*env(n, 0.001, 14)+0.25*rng.standard_normal(n)*env(n, 0.001, 60)
    if kind == "boom":
        n = int(.6*SR); t = np.arange(n)/SR; f = 90*np.exp(-t*5)+40; return 0.7*np.sin(2*np.pi*np.cumsum(f)/SR)*env(n, 0.004, 6)
    if kind == "tick":
        n = int(.03*SR); return 0.18*rng.standard_normal(n)*env(n, 0.0005, 180)
    if kind == "paper":
        n = int(.25*SR); x = rng.standard_normal(n); y = x-np.convolve(x, np.ones(4)/4, "same"); t = np.arange(n)/SR; return 0.2*y*np.sin(np.pi*t/0.25)
    if kind == "coins":
        out = np.zeros(int(1.0*SR))
        for k in range(10):
            s = int(k*0.08*SR); n = int(.15*SR); t = np.arange(n)/SR; fr = rng.uniform(2500, 4200)
            out[s:s+n] += 0.15*np.sin(2*np.pi*fr*t)*env(n, 0.001, 30)
        return out
    return np.zeros(1)
track = np.zeros(int((dur + 1) * SR)); seen = set()
for t, k in sorted(events):
    key = (round(t, 2), k)
    if key in seen or t < 0 or t >= dur: continue
    seen.add(key); s = snd(k); i = int(t * SR); track[i:i+len(s)] += s[:len(track)-i]
track += np.convolve(rng.standard_normal(len(track)), np.ones(200)/200, "same") * 0.02
track = np.clip(track, -1, 1)
sfx = os.path.join(pasta, "_sfx.wav")
with wave.open(sfx, "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((track*32767*0.9).astype(np.int16).tobytes())
print("efeitos:", dict(Counter(k for _, k in seen)))

# ---------- mixagem final
final = os.path.join(pasta, os.path.basename(pasta) + ".mp4")
narr = os.path.join(pasta, "narracao.mp3")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mudo, "-i", narr, "-i", sfx, "-filter_complex",
                "[2:a]volume=0.45[s];[1:a][s]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final], check=True)
os.remove(mudo); os.remove(sfx)
print("OK", final, f"{dur:.1f}s {W}x{H}")
