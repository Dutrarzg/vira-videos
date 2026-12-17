# A taça que o Brasil ganhou para sempre e perdeu em uma noite — Short 9:16
# Área visível do mundo no vertical: x 510..1410 (centro 960), y 0..1080.
from money_explainer import *
from vertical import make_render

OUT = (1080, 1920)
P = 0
F = TIM[0]
render = make_render(titulo="A TAÇA QUE SUMIU", frases=F)

def dur(i0, i1=None):
    i1 = i0 if i1 is None else i1
    return F[i1]['t1'] - F[i0]['t0']

# ---------------------------------------------------------------- elenco (personagens genéricos de época)
CAST['jogador'] = dict(skin='c', hair='short', hair_col=hexc('1e1715'), shirt=hexc('f2d130'), pants=hexc('2a5aa8'), shoes=hexc('f0f0f0'))
CAST['vigia'] = dict(skin='b', hair='short', hair_col=hexc('3a2a22'), shirt=hexc('5a6a8a'), pants=hexc('2a3040'), shoes=hexc('1a1616'), mustache=True, cap=hexc('2a3040'))
CAST['ladrao1'] = dict(skin='a', hair='short', hair_col=hexc('2b1f1a'), shirt=hexc('4a4a4a'), jacket=hexc('2a2a2e'), pants=hexc('22222a'), shoes=hexc('1a1616'), stubble=True, cap=hexc('1e1e22'))
CAST['ladrao2'] = dict(skin='b', hair='curly', hair_col=hexc('1e1715'), shirt=hexc('5a4a3a'), jacket=hexc('3a2e28'), pants=hexc('22222a'), shoes=hexc('1a1616'), mustache=True)
CAST['arrombador'] = dict(skin='c', hair='bald', hair_col=hexc('9a9a9a'), shirt=hexc('7a6a5a'), pants=hexc('3a3a44'), shoes=hexc('2d2a2a'), mustache=True, chubby=True)
CAST['policial'] = dict(skin='b', hair='short', hair_col=hexc('2b1f1a'), shirt=hexc('9ab0c8'), pants=hexc('2a3040'), shoes=hexc('1a1616'), cap=hexc('1e2a44'))
CAST['bancario'] = dict(skin='d', hair='slick', hair_col=hexc('5a4a3a'), shirt=hexc('f2efe8'), jacket=hexc('4a4a58'), tie=hexc('6a2a2a'), pants=hexc('4a4a58'), shoes=hexc('1a1616'), mustache=True)
CAST['comerciante'] = dict(skin='a', hair='short', hair_col=hexc('2b1f1a'), shirt=hexc('e8e0cc'), jacket=hexc('8a6a3a'), pants=hexc('5a4a3a'), shoes=hexc('3b2a1e'), mustache=True)

GOLD, GOLD_D, LAPIS = hexc('e8b83a'), hexc('b0802a'), hexc('2c4a9a')

# ---------------------------------------------------------------- objetos
def taca(c, x, y, s=1.0, t=0):
    """Jules Rimet estilizada: base azul, figura alada dourada segurando a taça. (x, y) = base."""
    c.save(); c.translate(x, y); c.scale(s, s)
    glow(c, 0, -150, 40, (1, 0.85, 0.4), 0.25, 4)
    rrect(c, -58, -62, 116, 62, 6); fs(c, LAPIS)
    rrect(c, -30, -44, 60, 24, 3); fs(c, GOLD, 2.5)
    poly(c, [(-34, -62), (34, -62), (20, -82), (-20, -82)]); fs(c, GOLD)
    # corpo
    poly(c, [(-20, -82), (20, -82), (14, -150), (24, -200), (-24, -200), (-14, -150)]); fs(c, GOLD)
    # asas
    for sx in (-1, 1):
        poly(c, [(sx*18, -196), (sx*78, -250), (sx*92, -236), (sx*40, -170)]); fs(c, GOLD_D)
    # braços erguidos + taça octogonal
    poly(c, [(-24, -200), (-46, -250), (-34, -256), (-12, -206)]); fs(c, GOLD)
    poly(c, [(24, -200), (46, -250), (34, -256), (12, -206)]); fs(c, GOLD)
    poly(c, [(-70, -300), (70, -300), (50, -250), (-50, -250)]); fs(c, GOLD)
    c.save(); c.translate(0, -300); c.scale(1, 0.22); c.arc(0, 0, 70, 0, 6.3); c.restore(); fs(c, GOLD_D)
    c.arc(0, -212, 14, 0, 6.3); fs(c, GOLD)
    # brilho
    k = 0.5 + 0.5*math.sin(t*3)
    c.move_to(-40, -290); c.line_to(-30, -258); stroke(c, 4, (1, 1, 0.9)); c.set_source_rgba(1, 1, 1, 0.3*k)
    c.restore()

def vitrine(c, x, y, s=1.0, vidro=True, com_taca=True, t=0, vidro_caido=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -190, 220, 190, 6); fs(c, hexc('5a3a26'))         # pedestal
    rrect(c, -100, -180, 200, 30, 4); fs(c, hexc('7a5236'))
    if com_taca: taca(c, 0, -190, 0.85, t)
    # moldura de madeira
    rrect(c, -140, -520, 280, 340, 8); c.set_source_rgba(0, 0, 0, 0); stroke(c, 16, hexc('8a5a34'))
    rrect(c, -140, -520, 280, 340, 8); stroke(c, 3)
    if vidro:
        rrect(c, -132, -512, 264, 324, 4); c.set_source_rgba(0.75, 0.9, 1, 0.18); c.fill()
        c.move_to(-100, -480); c.line_to(-40, -480 + 120); stroke(c, 6, (1, 1, 1));
        c.move_to(-70, -490); c.line_to(-30, -410); stroke(c, 3, (1, 1, 1))
    c.restore()
    if vidro_caido:
        c.save(); c.translate(x + 230*s, y); c.rotate(0.22); c.scale(s, s)
        rrect(c, -20, -330, 40, 330, 4); c.set_source_rgba(0.75, 0.9, 1, 0.35); c.fill_preserve(); stroke(c, 3)
        c.restore()

def cofre(c, x, y, s=1.0, aberto=False, t=0):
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

def predio(c, t):
    """Sede da CBF estilizada, com o nono andar aceso."""
    x0, w, base = 700, 520, 1000
    rrect(c, x0, 60, w, base - 60, 4); fs(c, hexc('3a3f52'))
    fh = 80
    for f in range(11):
        yy = base - (f + 1)*fh
        for i in range(5):
            xx = x0 + 30 + i*98
            lit = (f == 8)
            if lit: glow(c, xx + 35, yy + 40, 30, (1, 0.85, 0.45), 0.35, 3)
            rrect(c, xx, yy + 16, 70, 48, 3)
            c.set_source_rgba(*(hexc('ffd877') if lit else hexc('22263a'))); c.fill_preserve(); stroke(c, 2)
    rrect(c, x0 + w/2 - 60, base - 90, 120, 90, 4); fs(c, hexc('22263a'))

def cadinho(c, x, y, t):
    glow(c, x, y - 120, 90, (1, 0.5, 0.15), 0.6, 4)
    poly(c, [(x - 150, y - 200), (x + 150, y - 200), (x + 100, y), (x - 100, y)]); fs(c, hexc('4a4a50'))
    c.save(); c.translate(x, y - 200); c.scale(1, 0.25); c.arc(0, 0, 150, 0, 6.3); c.restore()
    c.set_source_rgba(1, 0.55 + 0.1*math.sin(t*6), 0.15, 1); c.fill_preserve(); stroke(c, 3)

def ano(c, lt, t0, t1, x, y, a, b, size=170, col=(1, 0.86, 0.35)):
    if lt < t0: return
    v = int(round(lerp(a, b, ease((lt - t0)/max(0.3, t1 - t0)))))
    bigword(c, lt, t0, x, y, str(v), size, col, rot=0)

def dividir(shot, frac, *rest_args, **rest_kw):
    """Divide uma frase longa em duas cenas: retorna (cena1, cena2)."""
    mid = shot.t0 + (shot.t1 - shot.t0)*frac
    s2 = Shot(*rest_args, **rest_kw); s2.t0 = mid; s2.t1 = shot.t1; shot.t1 = mid
    return shot, s2

# ---------------------------------------------------------------- cenas
def shots():
    L = []

    # 0 — 1970, tricampeão
    jog = C('jogador', 960, 1.15, pose='up', expr='happy')
    def o0(c, lt):
        taca(c, 960, head_y(jog) - 45, 0.6, lt)
        tag(c, lt, 0.5, 700, 250, "1970", "Copa do México")
        stamp(c, lt, dur(0)*0.55, 1210, 700, "TRICAMPEÃO", rot=0.06)
    L.append(Shot(P, 0, 0, 'stage', [jog], o0))

    # 1 — para sempre
    def o1(c, lt):
        taca(c, 960, 900, 1.9, lt)
        bigword(c, lt, dur(1)*0.55, 960, 150, "PARA SEMPRE", 96, (1, 0.86, 0.35))
    L.append(Shot(P, 1, 1, 'plain', [], o1, bgargs=dict(a='3a2a10', b='0e0a06'), zoom=(1.0, 1.08)))

    # 2 — durou treze anos
    def o2(c, lt):
        ano(c, lt, 0.1, dur(2)*0.6, 960, 520, 1970, 1983)
        tag(c, lt, dur(2)*0.62, 960, 720, "13 ANOS")
    L.append(Shot(P, 2, 2, 'plain', [], o2, bgargs=dict(a='2a2030', b='0a0810')))

    # 3a — renderam o vigia
    l1 = C('ladrao1', 700, 1.15, pose='point', expr='angry')
    vg = C('vigia', 960, 1.15, pose='up', expr='shock')
    l2 = C('ladrao2', 1220, 1.15, pose='hips', expr='angry', flip=True)
    def o3(c, lt):
        tag(c, lt, 0.3, 960, 140, "19 DE DEZEMBRO", "1983 · à noite")
    s3a = Shot(P, 3, 3, 'street', [l1, vg, l2], o3, bgargs=dict(mood='night'))
    # 3b — nono andar
    def o3b(c, lt):
        tag(c, lt, 0.3, 960, 120, "SEDE DA CBF", "Centro do Rio")
        arrow_label(c, lt, 1.2, 1265, 170, 1215, 330, "9º ANDAR")
    s3a, s3b = dividir(s3a, 0.42, P, 3, 3, 'street', [], o3b, fg=predio, bgargs=dict(mood='night', lamps=False), zoom=(1.0, 1.1))
    L += [s3a, s3b]

    # 4 — a original na vitrine
    def o4(c, lt):
        vitrine(c, 960, 1000, 1.25, t=lt)
        tag(c, lt, 0.3, 960, 110, "A ORIGINAL")
        arrow_label(c, lt, dur(4)*0.5, 1200, 230, 1110, 430, "vidro blindado")
    L.append(Shot(P, 4, 4, 'office', [], o4, bgargs=dict(mood='night')))

    # 5 — a réplica no cofre
    def o5(c, lt):
        cofre(c, 960, 1000, 1.4)
        tag(c, lt, 0.2, 960, 170, "A RÉPLICA", "trancada no cofre")
    L.append(Shot(P, 5, 5, 'office', [], o5, bgargs=dict(mood='night')))

    # 6 — o ponto fraco: moldura de madeira
    def o6(c, lt):
        vitrine(c, 960, 1300, 1.9, t=lt)
        arrow_label(c, lt, dur(6)*0.45, 1040, 120, 1180, 330, "moldura de MADEIRA")
    L.append(Shot(P, 6, 6, 'office', [], o6, bgargs=dict(mood='night'), zoom=(1.0, 1.15)))

    # 7 — pé de cabra e fuga
    r1 = C('ladrao1', 1230, 1.1, pose='hold', expr='sly', flip=True)
    r2 = C('ladrao2', 690, 1.1, pose='idle', expr='sly')
    def bg7(c, t): pass
    def o7(c, lt):
        vitrine(c, 960, 1000, 1.0, vidro=False, com_taca=False, vidro_caido=True, t=lt)
        pe_de_cabra(c, 790, 800, 1.0, ang=-0.45)
        taca(c, 1150, 760, 0.45, lt)
    L.append(Shot(P, 7, 7, 'office', [r2, r1], o7, bgargs=dict(mood='night')))

    # 8 — o arrombador que disse não
    ar = C('arrombador', 760, 1.15, pose='cross', expr='angry')
    po = C('policial', 1180, 1.12, pose='hold', expr='neutral', flip=True)
    def o8(c, lt):
        tag(c, lt, 0.3, 760, 150, "O ARROMBADOR", "recusou o plano")
        tag(c, lt, dur(8)*0.6, 1180, 300, "DENUNCIOU", "à polícia", rot=0.05)
    L.append(Shot(P, 8, 8, 'street', [ar, po], o8, bgargs=dict(mood='night')))

    # 9 — quatro condenados
    g = [C('bancario', 680, 0.9, pose='cross', expr='neutral'), C('ladrao1', 870, 0.9, expr='sad'),
         C('ladrao2', 1055, 0.9, expr='sad'), C('comerciante', 1245, 0.9, pose='hips', expr='neutral', flip=True)]
    def o9(c, lt):
        stamp(c, lt, 0.3, 960, 120, "CONDENADOS", rot=-0.04)
        tag(c, lt, dur(9)*0.45, 720, 330, "O MENTOR", "bancário")
        tag(c, lt, dur(9)*0.72, 1200, 330, "COMERCIANTE", "de ouro, argentino", rot=0.05)
    L.append(Shot(P, 9, 9, 'stage', g, o9))

    # 10 — versão da polícia: derretida
    def o10(c, lt):
        cadinho(c, 960, 900, lt)
        tag(c, lt, 0.3, 960, 150, "VERSÃO DA POLÍCIA")
        bigword(c, lt, dur(10)*0.6, 960, 360, "DERRETIDA", 100, (1, 0.7, 0.35))
    L.append(Shot(P, 10, 10, 'plain', [], o10, bgargs=dict(a='3a1a10', b='0c0604')))

    # 11 — sem provas
    def o11(c, lt):
        d = dur(11)
        qlist(c, lt, 960, 540, "DERRETIDA?", [(d*0.08, "Comerciante negou", 'x'), (d*0.35, "Nenhuma prova material", 'x'),
                                               (d*0.68, "Nem era ouro maciço", 'x')], w=760, t0=0)
    L.append(Shot(P, 11, 11, 'plain', [], o11, bgargs=dict(a='2e3a5a', b='0c1020')))

    # 12 — nunca foi encontrada
    def o12(c, lt):
        vitrine(c, 960, 1000, 1.25, vidro=False, com_taca=False, t=lt)
        icon(c, lt, 0.3, 960, 640, 'question', 1.6)
        tag(c, lt, 0.5, 960, 110, "NUNCA ENCONTRADA")
    L.append(Shot(P, 12, 12, 'office', [], o12, bgargs=dict(mood='night')))

    # 13 — fecho: cópia no cofre, original na vitrine
    def o13(c, lt):
        d = dur(13)
        cofre(c, 1190, 1000, 0.95)
        vitrine(c, 730, 1000, 0.95, t=lt)
        tag(c, lt, d*0.3, 1190, 560, "CÓPIA", "no cofre", rot=0.04)
        tag(c, lt, d*0.6, 730, 350, "ORIGINAL", "na vitrine")
    L.append(Shot(P, 13, 13, 'office', [], o13, bgargs=dict(mood='night'), zoom=(1.08, 1.0)))
    return L
