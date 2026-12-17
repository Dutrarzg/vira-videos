# Layout vertical 9:16 para Shorts/Reels, reaproveitando as cenas horizontais (mundo 1920x1080).
# A cena é ampliada (ESC) e recortada no centro (FX), com faixa de título em cima e legenda embaixo.
# Área visível do mundo: x de FX-450 a FX+450 (com ESC=1.2). Posicione personagens e overlays aí dentro.
# Uso no video.py:
#   from vertical import make_render
#   OUT = (1080, 1920)
#   render = make_render(titulo="A TAÇA QUE SUMIU", frases=TIM[0])
import cairo, subprocess
from engine import W, H, FPS, ease, back_out, clamp, rrect, wrap, text_c, font, hexc

OW, OH = 1080, 1920

def make_render(titulo="", frases=(), ESC=1.2, FX=960, FY=540, cor_faixa=('120c10', '1e1418'), cor_titulo=(1, 0.86, 0.35)):
    wh = H * ESC; top = (OH - wh) / 2  # 312
    def faixa(c):
        g = cairo.LinearGradient(0, 0, 0, OH)
        g.add_color_stop_rgba(0, *hexc(cor_faixa[1])); g.add_color_stop_rgba(1, *hexc(cor_faixa[0]))
        c.set_source(g); c.paint()
    def titulo_(c, t):
        if not titulo: return
        k = back_out(t / 0.5)
        lines = wrap(c, titulo, 78, OW - 120)
        y0 = top / 2 - (len(lines) - 1) * 44 + 28
        c.save(); c.translate(OW / 2, 0); c.scale(max(k, 0.001), max(k, 0.001)) if k < 1 else None
        for i, l in enumerate(lines):
            text_c(c, l, 3, y0 + i * 88 + 4, 78, (0, 0, 0, 0.5)); text_c(c, l, 0, y0 + i * 88, 78, cor_titulo)
        c.restore()
    # legendas em blocos de até ~8 palavras, com tempo proporcional dentro da frase
    blocos = []
    for f in frases:
        ws = f['text'].split(); n = max(1, -(-len(ws) // 8)); per = -(-len(ws) // n)
        partes = [ws[i:i + per] for i in range(0, len(ws), per)]; tot = len(ws); acc = 0
        for p in partes:
            a = f['t0'] + (f['t1'] - f['t0']) * acc / tot; acc += len(p)
            b = f['t0'] + (f['t1'] - f['t0']) * acc / tot
            blocos.append({'t0': a, 't1': b, 'text': " ".join(p)})
    def legenda(c, t):
        fr = next((f for f in blocos if f['t0'] <= t < f['t1']), None)
        if not fr: return
        lines = wrap(c, fr['text'], 50, OW - 140)
        y_area = top + wh; h_area = OH - y_area
        lh = 64; y0 = y_area + (h_area - len(lines) * lh) / 2 + 46
        a = clamp((t - fr['t0']) / 0.15)
        for i, l in enumerate(lines):
            text_c(c, l, OW / 2 + 3, y0 + i * lh + 3, 50, (0, 0, 0, 0.6 * a)); text_c(c, l, OW / 2, y0 + i * lh, 50, (1, 1, 1, a))
    def render(shots, dur, out, stills=None):
        def frame(t):
            surf = cairo.ImageSurface(cairo.FORMAT_RGB24, OW, OH); c = cairo.Context(surf)
            faixa(c)
            sh = next((s for s in shots if s.t0 <= t < s.t1), shots[-1])
            c.save()
            c.rectangle(0, top, OW, wh); c.clip()
            c.translate(OW / 2, top + wh / 2); c.scale(ESC, ESC); c.translate(-FX, -FY)
            c.rectangle(0, 0, W, H); c.clip()
            sh.render(c, t)
            f = 0
            if sh is not shots[0]: f = max(f, 1 - ease((t - sh.t0) / 0.25))
            if sh is not shots[-1]: f = max(f, ease((t - (sh.t1 - 0.2)) / 0.2))
            if f > 0: c.set_source_rgba(0, 0, 0, f * 0.9); c.paint()
            c.restore()
            # bordas da cena
            c.rectangle(0, top, OW, 4); c.rectangle(0, top + wh - 4, OW, 4); c.set_source_rgba(*cor_titulo[:3], 0.8); c.fill()
            titulo_(c, t); legenda(c, t)
            g = max(1 - ease(t / 0.5), ease((t - (dur - 0.8)) / 0.8))
            if g > 0: c.set_source_rgba(0, 0, 0, g); c.paint()
            return surf
        if stills: return [frame(t) for t in stills]
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(int(dur * FPS)): p.stdin.write(bytes(frame(i / FPS).get_data()))
        p.stdin.close(); p.wait()
    return render
