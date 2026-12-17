# Cenários extras (mundo 1920x1080, pés em y=1035). Registra no SETS do money_explainer:
#   from cenarios import registrar_cenarios; registrar_cenarios()
# Depois use o nome no Corte/Shot: 'cabine', 'ceu', 'aeroporto', 'rio', 'floresta'.
import math, random
from engine import *
import money_explainer as _ME

def set_cabine(c, t, mood='night'):
    """Interior de avião: bagageiros, janelas, poltronas e corredor."""
    g = cairo.LinearGradient(0, 0, 0, 860); g.add_color_stop_rgba(0, *hexc('bdb6a6')); g.add_color_stop_rgba(1, *hexc('e2dccd'))
    c.rectangle(0, 0, W, 860); c.set_source(g); c.fill()
    # bagageiros
    c.rectangle(0, 0, W, 250); c.set_source_rgba(*hexc('d8d2c2')); c.fill()
    for x in range(-40, W + 240, 240):
        rrect(c, x + 6, 110, 228, 130, 14); fs(c, hexc('ece7da'), 3)
        c.move_to(x + 60, 225); c.line_to(x + 180, 225); stroke(c, 4, hexc('9a9282'))
    c.rectangle(0, 250, W, 12); c.set_source_rgba(*hexc('8a8272')); c.fill()
    # janelas
    sk = MOODS.get(mood, MOODS['night'])['sky']
    for x in range(80, W + 240, 240):
        rrect(c, x - 42, 320, 84, 120, 36); fs(c, hexc(sk[1]), 5)
        rrect(c, x - 30, 334, 60, 92, 26); c.set_source_rgba(1, 1, 1, 0.12); c.fill()
    # poltronas (fileira ao fundo)
    for x in range(-20, W + 240, 240):
        rrect(c, x - 80, 560, 160, 330, 28); fs(c, hexc('2e4a7a'), 5)
        rrect(c, x - 62, 572, 124, 60, 16); fs(c, hexc('f2f0ea'), 3)
        rrect(c, x - 96, 760, 34, 120, 10); fs(c, hexc('243a62'), 3)
    # chão e corredor
    c.rectangle(0, 860, W, H - 860); c.set_source_rgba(*hexc('7a6e60')); c.fill()
    c.rectangle(0, 900, W, 140); c.set_source_rgba(*hexc('8a3a3a')); c.fill()
    for x in range(0, W, 60):
        c.move_to(x, 900); c.line_to(x + 30, 1040); stroke(c, 2, hexc('7a3030'))

def _arvores(c, base, n, cor, h0=160, h1=320, seed=3):
    random.seed(seed)
    x = -100
    while x < W + 120:
        h = random.uniform(h0, h1); w = h*0.45
        poly(c, [(x, base), (x + w/2, base - h), (x + w, base)]); c.set_source_rgba(*cor); c.fill()
        x += random.uniform(w*0.45, w*0.8)

def set_ceu(c, t, mood='night', chao=False, nuvens=True):
    """Céu aberto (para aviões voando); chao=True põe uma mata escura embaixo."""
    m = MOODS.get(mood, MOODS['night']); sky(c, m)
    if mood == 'night':
        stars(c, 0.6); sun(c, 1500, 190, 46, m, moon=True)
    if nuvens:
        cc = (0.85, 0.88, 1, 0.16) if mood == 'night' else (1, 1, 1, 0.75)
        for i, (x, y, s) in enumerate(((200, 300, 1.4), (900, 180, 1.1), (1400, 420, 1.6), (620, 560, 1.2), (1700, 650, 1.0))):
            cloud(c, (x - t*12*(1 + i*0.15)) % (W + 400) - 200, y, s, cc)
    if chao:
        _arvores(c, 1080, 0, hexc('0e1a1c') if mood == 'night' else hexc('2e5a3a'), 140, 260, 5)

def set_aeroporto(c, t, mood='night'):
    m = MOODS.get(mood, MOODS['night']); sky(c, m)
    if mood == 'night': stars(c, 0.4)
    skyline(c, 760, m, t, far=True)
    # terminal
    c.rectangle(80, 520, 620, 240); c.set_source_rgba(*hexc('3a4258' if mood == 'night' else '9aa6b8')); c.fill()
    for x in range(110, 680, 70):
        c.rectangle(x, 560, 46, 150); c.set_source_rgba(*hexc(m['win'], 0.85)); c.fill()
    c.rectangle(560, 400, 60, 120); c.set_source_rgba(*hexc('2e3446' if mood == 'night' else '8a96a8')); c.fill()
    rrect(c, 530, 360, 120, 60, 10); fs(c, hexc('4a5470' if mood == 'night' else 'b0bccc'), 3)
    # pátio
    c.rectangle(0, 760, W, H - 760); c.set_source_rgba(*hexc('2c2c34' if mood == 'night' else '6a6a72')); c.fill()
    for x in range(0, W, 220):
        c.rectangle(x, 1000, 120, 14); c.set_source_rgba(0.95, 0.8, 0.25, 0.9); c.fill()
    if mood == 'night':
        for x in range(60, W, 180):
            c.arc(x, 770, 5, 0, 6.3); c.set_source_rgba(0.4, 0.6, 1, 0.9); c.fill()

def set_rio(c, t, mood='day'):
    m = MOODS.get(mood, MOODS['day']); sky(c, m)
    _arvores(c, 640, 0, hexc('4a7a4a'), 120, 240, 9)
    _arvores(c, 660, 0, hexc('2e5a36'), 140, 260, 4)
    g = cairo.LinearGradient(0, 640, 0, 820); g.add_color_stop_rgba(0, *hexc('5a8ab0')); g.add_color_stop_rgba(1, *hexc('3a6a90'))
    c.rectangle(0, 640, W, 180); c.set_source(g); c.fill()
    for i in range(14):
        x = (i*170 + t*30) % (W + 200) - 100; y = 670 + (i*37) % 130
        c.move_to(x, y); c.line_to(x + 60, y); stroke(c, 3, (1, 1, 1, 0.35))
    c.move_to(0, 820)
    for x in range(0, W + 80, 80): c.line_to(x, 820 + 10*math.sin(x*0.02))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source_rgba(*hexc('d8c08a')); c.fill()
    random.seed(2)
    for _ in range(60):
        c.arc(random.uniform(0, W), random.uniform(840, 1070), random.uniform(2, 5), 0, 6.3); c.set_source_rgba(*hexc('b89a62')); c.fill()

def set_floresta(c, t, mood='night'):
    m = MOODS.get(mood, MOODS['night']); sky(c, m)
    if mood == 'night': stars(c, 0.5)
    _arvores(c, 820, 0, hexc('1c2a30'), 260, 520, 7)
    _arvores(c, 1080, 0, hexc('0e161a'), 380, 700, 8)

def registrar_cenarios():
    _ME.SETS.update(cabine=set_cabine, ceu=set_ceu, aeroporto=set_aeroporto, rio=set_rio, floresta=set_floresta)
