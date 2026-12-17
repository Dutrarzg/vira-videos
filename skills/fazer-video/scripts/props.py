# Objetos de cena reaproveitáveis (desenhados em coordenadas do mundo 1920x1080).
# from props import *
import math
from engine import *

GOLD, GOLD_D, LAPIS = hexc('e8b83a'), hexc('b0802a'), hexc('2c4a9a')

# Elenco genérico de época extra (personagens originais). Adicione ao CAST com registrar_elenco().
ELENCO = {
    'jogador': dict(skin='c', hair='short', hair_col=hexc('1e1715'), shirt=hexc('f2d130'), pants=hexc('2a5aa8'), shoes=hexc('f0f0f0')),
    'vigia': dict(skin='b', hair='short', hair_col=hexc('3a2a22'), shirt=hexc('5a6a8a'), pants=hexc('2a3040'), shoes=hexc('1a1616'), mustache=True, cap=hexc('2a3040')),
    'ladrao1': dict(skin='a', hair='short', hair_col=hexc('2b1f1a'), shirt=hexc('4a4a4a'), jacket=hexc('2a2a2e'), pants=hexc('22222a'), shoes=hexc('1a1616'), stubble=True, cap=hexc('1e1e22')),
    'ladrao2': dict(skin='b', hair='curly', hair_col=hexc('1e1715'), shirt=hexc('5a4a3a'), jacket=hexc('3a2e28'), pants=hexc('22222a'), shoes=hexc('1a1616'), mustache=True),
    'arrombador': dict(skin='c', hair='bald', hair_col=hexc('9a9a9a'), shirt=hexc('7a6a5a'), pants=hexc('3a3a44'), shoes=hexc('2d2a2a'), mustache=True, chubby=True),
    'policial': dict(skin='b', hair='short', hair_col=hexc('2b1f1a'), shirt=hexc('9ab0c8'), pants=hexc('2a3040'), shoes=hexc('1a1616'), cap=hexc('1e2a44')),
    'bancario': dict(skin='d', hair='slick', hair_col=hexc('5a4a3a'), shirt=hexc('f2efe8'), jacket=hexc('4a4a58'), tie=hexc('6a2a2a'), pants=hexc('4a4a58'), shoes=hexc('1a1616'), mustache=True),
    'comerciante': dict(skin='a', hair='short', hair_col=hexc('2b1f1a'), shirt=hexc('e8e0cc'), jacket=hexc('8a6a3a'), pants=hexc('5a4a3a'), shoes=hexc('3b2a1e'), mustache=True),
}
def registrar_elenco():
    for k, v in ELENCO.items(): CAST.setdefault(k, v)

def taca(c, x, y, s=1.0, t=0):
    """Jules Rimet estilizada: base azul, figura alada dourada erguendo a taça. (x, y) = base."""
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -150, 40, (1, 0.85, 0.4), 0.25, 4)
    rrect(c, -58, -62, 116, 62, 6); fs(c, LAPIS)
    rrect(c, -30, -44, 60, 24, 3); fs(c, GOLD, 2.5)
    poly(c, [(-34, -62), (34, -62), (20, -82), (-20, -82)]); fs(c, GOLD)
    poly(c, [(-20, -82), (20, -82), (14, -150), (24, -200), (-24, -200), (-14, -150)]); fs(c, GOLD)
    for sx in (-1, 1):
        poly(c, [(sx*18, -196), (sx*78, -250), (sx*92, -236), (sx*40, -170)]); fs(c, GOLD_D)
    poly(c, [(-24, -200), (-46, -250), (-34, -256), (-12, -206)]); fs(c, GOLD)
    poly(c, [(24, -200), (46, -250), (34, -256), (12, -206)]); fs(c, GOLD)
    poly(c, [(-70, -300), (70, -300), (50, -250), (-50, -250)]); fs(c, GOLD)
    c.save(); c.translate(0, -300); c.scale(1, 0.22); c.arc(0, 0, 70, 0, 6.3); c.restore(); fs(c, GOLD_D)
    c.arc(0, -212, 14, 0, 6.3); fs(c, GOLD)
    c.move_to(-40, -290); c.line_to(-30, -258); stroke(c, 4, (1, 1, 0.9))
    c.restore()

def vitrine(c, x, y, s=1.0, vidro=True, com_taca=True, t=0, vidro_caido=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -190, 220, 190, 6); fs(c, hexc('5a3a26'))
    rrect(c, -100, -180, 200, 30, 4); fs(c, hexc('7a5236'))
    if com_taca: taca(c, 0, -190, 0.85, t)
    rrect(c, -140, -520, 280, 340, 8); stroke(c, 16, hexc('8a5a34'))
    rrect(c, -140, -520, 280, 340, 8); stroke(c, 3)
    if vidro:
        rrect(c, -132, -512, 264, 324, 4); c.set_source_rgba(0.75, 0.9, 1, 0.18); c.fill()
        c.move_to(-100, -480); c.line_to(-40, -360); stroke(c, 6, (1, 1, 1))
        c.move_to(-70, -490); c.line_to(-30, -410); stroke(c, 3, (1, 1, 1))
    c.restore()
    if vidro_caido:
        c.save(); c.translate(x + 230*s, y); c.rotate(0.22); c.scale(s, s)
        rrect(c, -20, -330, 40, 330, 4); c.set_source_rgba(0.75, 0.9, 1, 0.35); c.fill_preserve(); stroke(c, 3)
        c.restore()

def cofre(c, x, y, s=1.0, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -130, -300, 260, 300, 14); fs(c, hexc('5a6068'))
    rrect(c, -110, -280, 220, 260, 10); fs(c, hexc('6e757e'))
    c.arc(30, -150, 38, 0, 6.3); fs(c, hexc('b8bec6'))
    for i in range(8):
        a = i*math.pi/4; c.move_to(30 + 26*math.cos(a), -150 + 26*math.sin(a)); c.line_to(30 + 34*math.cos(a), -150 + 34*math.sin(a)); stroke(c, 3)
    rrect(c, -90, -170, 20, 60, 6); fs(c, hexc('b8bec6'))
    for dx in (-100, 80): rrect(c, dx, -6, 26, 10, 3); fs(c, hexc('3a3e44'))
    c.restore()

def pe_de_cabra(c, x, y, s=1.0, ang=-0.7):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -8, -170, 16, 190, 6); fs(c, hexc('b03a2a'))
    c.move_to(0, -170); c.curve_to(0, -200, 30, -205, 40, -190); stroke(c, 14, hexc('b03a2a'))
    c.restore()

def predio(c, t, x0=700, w=520, base=1000, andares=11, aceso=8):
    """Prédio de escritórios com um andar aceso (aceso = índice do andar, 0 = térreo)."""
    rrect(c, x0, base - andares*80 - 20, w, andares*80 + 20, 4); fs(c, hexc('3a3f52'))
    for f in range(andares):
        yy = base - (f + 1)*80
        for i in range(5):
            xx = x0 + 30 + i*98; lit = (f == aceso)
            if lit: glow(c, xx + 35, yy + 40, 30, (1, 0.85, 0.45), 0.35, 3)
            rrect(c, xx, yy + 16, 70, 48, 3)
            c.set_source_rgba(*(hexc('ffd877') if lit else hexc('22263a'))); c.fill_preserve(); stroke(c, 2)
    rrect(c, x0 + w/2 - 60, base - 90, 120, 90, 4); fs(c, hexc('22263a'))

def cadinho(c, x, y, t):
    glow(c, x, y - 120, 90, (1, 0.5, 0.15), 0.6, 4)
    poly(c, [(x - 150, y - 200), (x + 150, y - 200), (x + 100, y), (x - 100, y)]); fs(c, hexc('4a4a50'))
    c.save(); c.translate(x, y - 200); c.scale(1, 0.25); c.arc(0, 0, 150, 0, 6.3); c.restore()
    c.set_source_rgba(1, 0.55 + 0.1*math.sin(t*6), 0.15, 1); c.fill_preserve(); stroke(c, 3)

def aviao(c, x, y, s=0.55, ang=0.0, escada=0.0, aleta=False, destaque=0.0):
    """Jato comercial de perfil, nariz para a direita. (x, y) = centro da fuselagem; ~1000*s de comprimento.
    escada: 0..1 abre a escada traseira (embaixo da cauda). aleta: desenha a trava da escada; destaque: brilho nela."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    poly(c, [(-60, 20), (150, 20), (-30, 150), (-130, 150)]); fs(c, hexc('c4c9d2'), 5)       # asa de trás
    poly(c, [(-500, -50), (-420, -50), (-470, -240), (-530, -240)]); fs(c, hexc('e4e7ec'), 5)  # deriva
    rrect(c, -590, -262, 190, 26, 12); fs(c, hexc('d8dce2'), 5)                                # estabilizador em T
    # escada traseira (abre girando para baixo)
    if escada > 0:
        a = escada*1.15
        c.save(); c.translate(-470, 50); c.rotate(a)
        rrect(c, -18, -8, 36, 210, 6); fs(c, hexc('9aa0aa'), 4)
        for k in range(1, 7): c.move_to(-16, k*30); c.line_to(16, k*30); stroke(c, 3)
        c.restore()
    rrect(c, -520, -62, 1040, 124, 62); fs(c, hexc('eef0f4'), 5)                               # fuselagem
    c.rectangle(-500, -2, 980, 16); c.set_source_rgba(*hexc('c43a3a')); c.fill()
    for i in range(15): c.arc(-360 + i*52, -22, 9, 0, 6.3); c.set_source_rgba(*hexc('2a3a5a')); c.fill()
    poly(c, [(440, -42), (488, -24), (446, -18)]); fs(c, hexc('2a3a5a'), 3)                   # cabine de comando
    for dy in (-110, -40):                                                                     # motores traseiros
        rrect(c, -480, dy, 150, 48, 22); fs(c, hexc('bfc4cc'), 5)
        c.arc(-330, dy + 24, 14, 0, 6.3); c.set_source_rgba(0.2, 0.2, 0.24, 1); c.fill()
    poly(c, [(-40, 25), (170, 25), (40, 170), (-60, 170)]); fs(c, hexc('d2d6dd'), 5)          # asa da frente
    if aleta:
        if destaque > 0: glow(c, -440, 72, 30, (1, 0.85, 0.3), 0.7*destaque, 3)
        c.move_to(-440, 60); c.line_to(-440, 92); stroke(c, 5)
        rrect(c, -456, 88, 34, 16, 5); fs(c, hexc('e8b83a') if destaque > 0 else hexc('8a9098'), 3)
    c.restore()

def maleta(c, x, y, s=1.0, aberta=False, t=0):
    """Maleta executiva; aberta mostra fios e cilindros vermelhos. (x, y) = base."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if aberta:
        rrect(c, -130, -330, 260, 170, 14); fs(c, hexc('4a3220'), 5)
        rrect(c, -116, -316, 232, 142, 10); fs(c, hexc('2a1e16'), 3)
    rrect(c, -130, -170, 260, 170, 14); fs(c, hexc('6a4a2e'), 5)
    if aberta:
        for k, dx in enumerate((-70, -30, 10)):
            rrect(c, dx, -160, 34, 120, 8); fs(c, hexc('c4302a'), 3)
        cores = ('e8b83a', '3a6ad0', 'e04a3a', '40a060')
        for k, col in enumerate(cores):
            c.move_to(-90, -150 + k*12)
            c.curve_to(-20, -200 + k*20 + 8*math.sin(t*3 + k), 40, -90, 100, -140 + k*22); stroke(c, 5, hexc(col))
    else:
        c.move_to(-130, -110); c.line_to(130, -110); stroke(c, 3)
        rrect(c, -40, -200, 80, 34, 12); stroke(c, 8)
        for dx in (-70, 70): c.rectangle(dx - 10, -124, 20, 18); fs(c, hexc('d8b84a'), 2)
    c.restore()

def bilhete(c, x, y, s=1.0, rot=-0.06):
    """Papel dobrado com rabiscos (sem texto legível)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -150, -100, 300, 200, 6); fs(c, hexc('fbf7ea'), 4)
    c.move_to(-150, 0); c.line_to(150, 0); stroke(c, 1.5, (0, 0, 0, 0.2))
    for k in range(5):
        c.move_to(-120, -70 + k*34)
        for i in range(10): c.line_to(-120 + i*24 + 12, -70 + k*34 + (4 if i % 2 else -4))
        stroke(c, 3, hexc('2a2a6a'))
    c.restore()

def paraquedas_mochila(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -60, -150, 120, 150, 18); fs(c, hexc('5a6a3a'), 4)
    rrect(c, -44, -130, 88, 50, 10); fs(c, hexc('4a5a30'), 3)
    for dx in (-30, 30): c.move_to(dx, -150); c.line_to(dx, -190); stroke(c, 6, hexc('3a3a2a'))
    c.restore()

def paraquedas_aberto(c, x, y, s=1.0, t=0):
    """Velame aberto; (x, y) = ponto onde as cordas se juntam (mãos do paraquedista)."""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(0.05*math.sin(t*1.5))
    top = -360
    for k in range(7):
        a0 = math.pi + k*math.pi/7; a1 = a0 + math.pi/7
        c.move_to(0, top); c.arc(0, top, 260, a0, a1); c.close_path()
        fs(c, hexc('e8e4da') if k % 2 else hexc('c4503a'), 4)
    for k in range(8):
        a = math.pi + k*math.pi/7
        c.move_to(260*math.cos(a), top); c.line_to(0, 0); stroke(c, 2.2)
    c.restore()

def nota(c, x, y, s=1.0, rot=0.0, podre=False):
    """Nota de dinheiro estilizada (verde); podre = desbotada e rasgada."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    base = hexc('a89a6a') if podre else hexc('8ab07a')
    rrect(c, -110, -48, 220, 96, 6); fs(c, base, 4)
    rrect(c, -96, -36, 192, 72, 4); stroke(c, 2.5, darker(base, 0.7))
    c.arc(0, 0, 26, 0, 6.3); fs(c, darker(base, 0.85), 2.5)
    font(c, 26); c.set_source_rgba(*darker(base, 0.55)); c.move_to(-90, -8); c.show_text("20"); c.move_to(62, 30); c.show_text("20")
    c.new_path()
    if podre:
        for hx, hy, r in ((70, -30, 18), (-80, 34, 14), (30, 40, 10)):
            c.arc(hx, hy, r, 0, 6.3); c.set_source_rgba(0.75, 0.62, 0.4, 1); c.fill()
    c.restore()

def notas_voando(c, lt, cx, cy, n=12, alcance=320, t0=0.0, podre=False):
    for i in range(n):
        k = max(0.0, lt - t0); ang = i*2.4
        r = min(alcance, k*(180 + i*25))
        nota(c, cx + r*math.cos(ang), cy + r*math.sin(ang)*0.6 + k*k*40, 0.45, ang + k*(1 + i*0.2), podre)

def jornal(c, x, y, s=1.0, titulo="", rot=-0.05):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -260, -330, 520, 660, 4); fs(c, hexc('f0ead8'), 4)
    c.rectangle(-230, -300, 460, 50); c.set_source_rgba(0.2, 0.2, 0.22, 1); c.fill()
    c.move_to(-230, -236); c.line_to(230, -236); stroke(c, 2)
    if titulo:
        sz = 80
        while True:
            font(c, sz); e = c.text_extents(titulo)
            if e.width < 440 or sz < 30: break
            sz -= 4
        c.set_source_rgba(0.1, 0.1, 0.1, 1); c.move_to(-e.width/2 - e.x_bearing, -150); c.show_text(titulo)
    rrect(c, -230, -100, 220, 180, 4); fs(c, hexc('c8c2b0'), 2)
    for k in range(12):
        c.move_to(10, -90 + k*20); c.line_to(230, -90 + k*20); stroke(c, 3, (0, 0, 0, 0.35))
    for k in range(8):
        c.move_to(-230, 110 + k*24); c.line_to(230, 110 + k*24); stroke(c, 3, (0, 0, 0, 0.35))
    c.restore()

def quadro_suspeitos(c, x, y, lt=0, n=8):
    """Quadro de cortiça com fichas de suspeitos (rosto com '?') ligadas por barbante vermelho."""
    rrect(c, x - 300, y - 220, 600, 440, 12); fs(c, hexc('b08a5a'), 5)
    pts = []
    for i in range(n):
        cx = x - 220 + (i % 4)*146; cy = y - 110 + (i // 4)*200 + (12 if i % 2 else -8)
        pts.append((cx, cy))
    for i in range(n - 1):
        k = clamp(lt*2 - i*0.25)
        if k <= 0: continue
        (a, b), (cc_, d) = pts[i], pts[i + 1]
        c.move_to(a, b); c.line_to(lerp(a, cc_, k), lerp(b, d, k)); stroke(c, 3, hexc('c42a2a'))
    for i, (cx, cy) in enumerate(pts):
        if lt < i*0.12: continue
        c.save(); c.translate(cx, cy); c.rotate(0.06*((i % 3) - 1))
        rrect(c, -55, -70, 110, 140, 4); fs(c, hexc('f4f0e4'), 3)
        c.arc(0, -15, 32, 0, 6.3); fs(c, hexc('fbf6ec'), 3)
        text_c(c, "?", 0, 0, 36)
        c.restore()
        c.arc(cx, cy - 64, 8, 0, 6.3); c.set_source_rgba(*hexc('d83a3a')); c.fill()

def mapa_seta(c, lt, t0, a, b, nome_a, nome_b):
    """Dois pontos com nomes e uma seta tracejada de a para b, desenhada ao longo do tempo."""
    if lt < t0: return
    k = ease((lt - t0)/0.7)
    for (px, py), nm in ((a, nome_a), (b, nome_b)):
        c.new_path(); c.arc(px, py, 18, 0, 6.3); fs(c, hexc('e8b83a'), 4)
        text_c(c, nm, px, py + 64, 40, (1, 1, 1))
    x = lerp(a[0], b[0], k); y = lerp(a[1], b[1], k)
    c.set_dash([18, 12]); c.move_to(*a); c.line_to(x, y); stroke(c, 7, (1, 1, 1)); c.set_dash([])

def ano(c, lt, t0, t1, x, y, a, b, size=170, col=(1, 0.86, 0.35)):
    """Ano contando de a até b (sem separador de milhar)."""
    if lt < t0: return
    v = int(round(lerp(a, b, ease((lt - t0)/max(0.3, t1 - t0)))))
    bigword(c, lt, t0, x, y, str(v), size, col, rot=0)
