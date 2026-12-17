# MODELO 2 — "curiosidade rápida" (vertical, tela cheia, cortes a cada 1-2s, legenda de UMA palavra).
# Uso no video.py:
#   from money_explainer import *
#   from rapido import *
#   OUT = (1080, 1920)
#   render = make_render_rapido(PASTA)            # PASTA = os.path.dirname(__file__)
#   def shots():
#       L = []
#       for (t0, t1) in partes(3, 3):             # frase 3 dividida em 3 cortes
#           L.append(Corte(t0, t1, 'street', [..], ov, fx=820, zoom=(1.0, 1.08)))
#       ...
# Área visível do mundo em cada corte: x de fx-304 a fx+304 (608 px), y 0..1080 (tela cheia).
# fx padrão 960. Varie fx e zoom entre cortes para dar a sensação de câmera.
import json, os, subprocess, cairo
from engine import W, H, FPS, ease, lerp, clamp, font, hexc, vignette, dust, MOODS
import money_explainer as _ME

OW, OH = 1080, 1920
ESC = OH / H  # 1.777: a altura do mundo preenche a tela

def partes(i0, n, i1=None):
    """Divide as frases i0..i1 do timing.json em n cortes de mesma duração. Retorna [(t0, t1), ...]."""
    F = _ME.TIM[0]; i1 = i0 if i1 is None else i1
    a, b = F[i0]['t0'], F[i1]['t1']; d = (b - a) / n
    return [(a + k*d, a + (k + 1)*d) for k in range(n)]

class Corte(_ME.Shot):
    """Igual ao Shot, mas com tempos absolutos e enquadramento próprio (fx = centro x no mundo)."""
    def __init__(self, t0, t1, bg, chars=(), ov=None, fx=960, zoom=(1.0, 1.08), fg=None, bgargs=None, focus=None, whoosh=False):
        self.t0, self.t1 = t0, t1
        self.bg, self.chars, self.ov, self.fg = bg, list(chars), ov, fg
        self.zoom, self.bgargs = zoom, bgargs or {}
        self.fx = fx; self.whoosh = whoosh
        self.focus = focus or (fx, H*0.55)

def carregar_palavras(pasta):
    p = os.path.join(pasta, "palavras.json")
    if os.path.exists(p): return json.load(open(p, encoding="utf-8"))
    # sem palavras.json: distribui as palavras de cada frase pelo número de letras
    out = []
    for f in _ME.TIM[0]:
        ws = f['text'].split(); tot = sum(len(w) + 1 for w in ws); acc = 0
        for w in ws:
            a = f['t0'] + (f['t1'] - f['t0']) * acc / tot; acc += len(w) + 1
            out.append({"t0": a, "t1": f['t0'] + (f['t1'] - f['t0']) * acc / tot, "w": w})
    return out

def palavra(c, t, pals, y=1180, size=86):
    pw = next((p for p in pals if p['t0'] <= t < max(p['t1'], p['t0'] + 0.12)), None)
    if not pw:  # mantém a última palavra até a próxima (sem piscar nas pausas curtas)
        ant = [p for p in pals if p['t1'] <= t and t - p['t1'] < 0.35]
        if not ant: return
        pw = ant[-1]
    txt = pw['w'].strip()
    k = clamp((t - pw['t0']) / 0.08); s = lerp(0.85, 1.0, k)
    font(c, size); e = c.text_extents(txt)
    c.save(); c.translate(OW/2, y); c.scale(s, s)
    c.move_to(-e.width/2 - e.x_bearing, e.height/2); c.text_path(txt)
    c.set_line_width(14); c.set_line_join(1); c.set_source_rgb(0, 0, 0); c.stroke_preserve()
    c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()

def make_render_rapido(pasta, legenda_y=1180, legenda_tam=86):
    pals = carregar_palavras(pasta)
    def render(shots, dur, out, stills=None):
        def frame(t):
            surf = cairo.ImageSurface(cairo.FORMAT_RGB24, OW, OH); c = cairo.Context(surf)
            sh = next((s for s in shots if s.t0 <= t < s.t1), shots[-1])
            fx = getattr(sh, 'fx', 960)
            c.save()
            c.translate(OW/2, 0); c.scale(ESC, ESC); c.translate(-fx, 0)
            c.rectangle(0, 0, W, H); c.clip()
            sh.render(c, t)
            c.restore()
            palavra(c, t, pals, legenda_y, legenda_tam)
            g = max(1 - ease(t / 0.3), ease((t - (dur - 0.6)) / 0.6))  # só entra/sai do vídeo; cortes secos
            if g > 0: c.set_source_rgba(0, 0, 0, g); c.paint()
            return surf
        if stills: return [frame(t) for t in stills]
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(int(dur * FPS)): p.stdin.write(bytes(frame(i / FPS).get_data()))
        p.stdin.close(); p.wait()
    return render
