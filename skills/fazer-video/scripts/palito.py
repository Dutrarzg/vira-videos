# Boneco palito animado (personagem original do canal), desenhado em pycairo.
# Uso (dentro de um video.py que já fez `from money_explainer import *`):
#   from palito import B, ativar_palito
#   ativar_palito()                       # faz os Shots/Cortes desenharem bonecos palito
#   b = B(dict(chapeu='policia', roupa=('camisa', '5a7ab0')), x=960, s=1.3, pose='idle', expr='neutral',
#         g=[(0.5, 'point'), (1.8, 'idle')], e=[(1.0, 'angry')], talk=[(0.2, 1.4)], anda=0, item=None)
# Coordenadas: (x, y) = pés; altura ~520*s. Cabeça em head_y(b) = y - 430*s.
# Estilos (dict): pele (hex da cabeça), chapeu ('bone','gorro','cartola','chef','policia','capacete','coroa','fedora',None),
#   cor_chapeu, cabelo ('curto','longo','coque','careca', None), cor_cabelo, bigode (bool),
#   roupa: None (palito puro) ou (tipo, cor) com tipo 'camisa'|'terno'|'vestido'|'jaleco'|'uniforme'; gravata (hex)
# anda: velocidade em px/s (negativa = para a esquerda); o boneco caminha e as pernas se movem.
# item: função item(c, lt) desenhada na mão da frente (origem = mão), ex.: lambda c, lt: taca(c, 0, 20, 0.4, lt)
import math
from engine import hexc, ease, clamp, lerp, stroke, rrect, poly, fs, LINE

TINTA = (0.10, 0.08, 0.09)
LW = 7.0

#            braço esq (a1, a2)   braço dir (a1, a2)      0 = para baixo, + = para fora; a2 = dobra do cotovelo
POSES_P = {
    'idle':    ((0.18, 0.08), (0.18, 0.08)),
    'up':      ((2.3, 0.1), (2.3, 0.1)),
    'point':   ((0.18, 0.08), (1.6, 0.0)),
    'wave':    ((0.18, 0.08), (2.5, -0.5)),
    'shrug':   ((0.9, 1.1), (0.9, 1.1)),
    'hips':    ((0.7, -1.9), (0.7, -1.9)),
    'cross':   ((-0.25, -1.45), (-0.25, -1.45)),
    'think':   ((0.18, 0.08), (2.08, 2.73)),
    'hold':    ((0.18, 0.08), (0.35, 1.15)),
    'present': ((0.18, 0.08), (1.1, 0.35)),
    'sad':     ((0.05, 0.0), (0.05, 0.0)),
    'run':     ((0.9, -1.6), (-0.6, -1.4)),
    'facepalm':((0.18, 0.08), (2.2, 2.35)),
}
#        sobr. interna, sobr. externa (dy, + = para baixo), boca
EXPR_P = {
    'neutral': (0, 0, 'reta'),
    'happy':   (-4, -2, 'sorriso'),
    'angry':   (9, -6, 'brava'),
    'worried': (-9, 4, 'triste'),
    'sad':     (-8, 5, 'triste'),
    'shock':   (-14, -12, 'o'),
    'sly':     (6, -8, 'malicia'),
    'think':   (-6, 2, 'lado'),
}

def B(estilo=None, x=960, s=1.2, pose='idle', expr='neutral', g=(), e=(), talk=(), anda=0.0, y=1035, flip=False, item=None, olhar=0):
    return dict(tipo='palito', st=estilo or {}, x=x, s=s, pose=pose, expr=expr, g=list(g), e=list(e), talk=list(talk),
                anda=anda, y=y, flip=flip, item=item, olhar=olhar, n='_palito')

def head_y_p(b): return b['y'] - 430*b['s']

def _dir(a, lado): return (lado*math.sin(a), math.cos(a))

def _pose_lerp(p1, p2, k):
    A, Bp = POSES_P[p1], POSES_P[p2]
    return tuple(tuple(lerp(A[i][j], Bp[i][j], k) for j in range(2)) for i in range(2))

def _pose_at(b, lt):
    cur = b['pose']
    for (tt, p) in b['g']:
        if lt >= tt:
            k = ease((lt - tt)/0.35)
            if k < 1: return _pose_lerp(cur, p, k), p
            cur = p
    return POSES_P[cur], cur

def _expr_at(b, lt):
    ex = b['expr']
    for tt, x in b['e']:
        if lt >= tt: ex = x
    return ex

def _braco(c, sx, sy, a1, a2, lado, L1=88, L2=82):
    d1 = _dir(a1, lado); ex, ey = sx + L1*d1[0], sy + L1*d1[1]
    d2 = _dir(a1 + a2, lado); hx, hy = ex + L2*d2[0], ey + L2*d2[1]
    c.move_to(sx, sy); c.line_to(ex, ey); c.line_to(hx, hy); stroke(c, LW, TINTA)
    c.arc(hx, hy, 11, 0, 6.3); c.set_source_rgb(*TINTA); c.fill()
    return hx, hy

def _perna(c, hx, hy, th, kn, lado, L1=100, L2=98):
    # th: ângulo da coxa (0 = para baixo, + = para a direita); kn: dobra do joelho (canela vai para trás)
    kx, ky = hx + L1*math.sin(th), hy + L1*math.cos(th)
    kx2, ky2 = kx + L2*math.sin(th - kn), ky + L2*math.cos(th - kn)
    c.move_to(hx, hy); c.line_to(kx, ky); c.line_to(kx2, ky2); stroke(c, LW, TINTA)
    c.save(); c.translate(kx2 + 10*lado, ky2); c.scale(1, 0.55); c.arc(0, 0, 16, 0, 6.3); c.restore()
    c.set_source_rgb(*TINTA); c.fill()

def _roupa(c, tipo, cor, gravata):
    col = hexc(cor) if isinstance(cor, str) else cor
    if tipo == 'vestido':
        poly(c, [(-30, -345), (30, -345), (62, -175), (-62, -175)])
    elif tipo in ('jaleco',):
        poly(c, [(-36, -345), (36, -345), (44, -150), (-44, -150)])
    else:
        rrect(c, -36, -350, 72, 165, 16)
    fs(c, col, 5)
    if tipo == 'terno':
        poly(c, [(-14, -350), (14, -350), (0, -300)]); fs(c, (0.96, 0.95, 0.92, 1), 3)
    if tipo == 'jaleco':
        c.move_to(0, -345); c.line_to(0, -150); stroke(c, 3, TINTA)
    if tipo == 'uniforme':
        for yy in (-320, -290, -260, -230): c.arc(0, yy, 4, 0, 6.3); c.set_source_rgba(1, 0.85, 0.3, 1); c.fill()
    if gravata:
        poly(c, [(-7, -340), (7, -340), (10, -270), (0, -255), (-10, -270)]); fs(c, hexc(gravata), 2.5)

def _chapeu(c, tipo, cor, hy):
    col = hexc(cor) if cor else None
    if tipo == 'bone':
        c.save(); c.translate(0, hy - 30)
        c.arc(0, 0, 66, math.pi, 2*math.pi); c.close_path(); fs(c, col or hexc('2a5aa8'), 5)
        rrect(c, 0, -8, 95, 16, 8); fs(c, col or hexc('2a5aa8'), 5); c.restore()
    elif tipo == 'gorro':
        c.save(); c.translate(0, hy - 26); c.arc(0, 0, 68, math.pi, 2*math.pi); c.close_path(); fs(c, col or hexc('2a2a30'), 5)
        rrect(c, -72, -10, 144, 22, 8); fs(c, darker_(col or hexc('2a2a30')), 4); c.restore()
    elif tipo == 'cartola':
        c.save(); c.translate(0, hy - 58)
        rrect(c, -90, 0, 180, 18, 8); fs(c, col or hexc('1e1a1e'), 5)
        rrect(c, -55, -120, 110, 124, 6); fs(c, col or hexc('1e1a1e'), 5)
        c.rectangle(-55, -24, 110, 16); c.set_source_rgba(*hexc('a8322c')); c.fill(); c.restore()
    elif tipo == 'chef':
        c.save(); c.translate(0, hy - 60)
        for dx, dy, r in ((-42, -40, 40), (0, -62, 46), (42, -40, 40)): c.new_sub_path(); c.arc(dx, dy, r, 0, 6.3)
        c.set_source_rgb(0.99, 0.99, 0.98); c.fill()
        rrect(c, -60, -36, 120, 46, 10); fs(c, (0.99, 0.99, 0.98, 1), 5); c.restore()
    elif tipo == 'policia':
        c.save(); c.translate(0, hy - 46)
        poly(c, [(-60, 6), (60, 6), (74, -46), (-74, -46)]); fs(c, col or hexc('1e2a44'), 5)
        c.save(); c.scale(1, 0.3); c.arc(0, 40, 80, 0, math.pi); c.restore(); fs(c, hexc('121212'), 4)
        c.arc(0, -20, 12, 0, 6.3); fs(c, hexc('e8c040'), 3); c.restore()
    elif tipo == 'capacete':
        c.save(); c.translate(0, hy - 20); c.arc(0, 0, 76, math.pi, 2*math.pi); c.close_path(); fs(c, col or hexc('6a6a5a'), 5)
        rrect(c, -86, -6, 172, 16, 6); fs(c, col or hexc('6a6a5a'), 4); c.restore()
    elif tipo == 'coroa':
        c.save(); c.translate(0, hy - 62)
        poly(c, [(-56, 10), (56, 10), (60, -46), (30, -14), (0, -56), (-30, -14), (-60, -46)]); fs(c, col or hexc('e8b83a'), 5)
        for dx in (-30, 0, 30): c.arc(dx, -4, 6, 0, 6.3); c.set_source_rgba(*hexc('c4303a')); c.fill()
        c.restore()
    elif tipo == 'fedora':
        c.save(); c.translate(0, hy - 50)
        c.save(); c.scale(1, 0.25); c.arc(0, 30, 100, 0, 6.3); c.restore(); fs(c, col or hexc('4a3a2e'), 5)
        poly(c, [(-56, 6), (56, 6), (46, -60), (0, -48), (-46, -60)]); fs(c, col or hexc('4a3a2e'), 5)
        c.rectangle(-55, -8, 110, 14); c.set_source_rgba(0.1, 0.08, 0.08, 1); c.fill(); c.restore()

def darker_(col, k=0.75): return (col[0]*k, col[1]*k, col[2]*k, 1)

def _cabelo(c, tipo, cor, hy):
    col = hexc(cor) if cor else hexc('2a1f1a')
    if tipo == 'curto':
        c.save(); c.translate(0, hy); c.arc(0, 0, 72, math.pi*1.05, math.pi*1.95); c.arc_negative(0, 10, 58, math.pi*1.9, math.pi*1.1); c.close_path(); fs(c, col, 4); c.restore()
    elif tipo == 'longo':
        c.save(); c.translate(0, hy)
        c.arc(0, 0, 76, math.pi*0.95, math.pi*2.05); c.line_to(80, 70); c.line_to(52, 70); c.line_to(50, 0)
        c.arc_negative(0, 4, 50, 0, math.pi); c.line_to(-52, 70); c.line_to(-80, 70); c.close_path(); fs(c, col, 4); c.restore()
    elif tipo == 'coque':
        c.arc(0, hy - 82, 30, 0, 6.3); fs(c, col, 4)
        c.save(); c.translate(0, hy); c.arc(0, 0, 72, math.pi*1.05, math.pi*1.95); c.arc_negative(0, 12, 58, math.pi*1.9, math.pi*1.1); c.close_path(); fs(c, col, 4); c.restore()

def _oculos(c, hy, ox):
    for sx in (-1, 1):
        rrect(c, sx*24 + ox - 21, hy - 17, 42, 26, 9); c.set_source_rgba(0.07, 0.07, 0.09, 1); c.fill()
        c.move_to(sx*24 + ox - 12, hy - 12); c.line_to(sx*24 + ox - 2, hy - 12); stroke(c, 3, (1, 1, 1, 0.35))
    c.move_to(-3 + ox, hy - 8); c.line_to(3 + ox, hy - 8); stroke(c, 4, TINTA)

def _rosto(c, hy, ex, blink, falando, lt, olhar, pele, oculos=False):
    c.arc(0, hy, 70, 0, 6.3); fs(c, pele, 5.5)
    bi, bo, boca = EXPR_P[ex]
    ox = olhar*6
    for sx in (-1, 1):
        exx = sx*24 + ox
        if blink:
            c.move_to(exx - 8, hy - 4); c.line_to(exx + 8, hy - 4); stroke(c, 4, TINTA)
        else:
            c.arc(exx, hy - 4, 7.5 if ex != 'shock' else 9, 0, 6.3); c.set_source_rgb(*TINTA); c.fill()
        # sobrancelha: interna perto do centro
        yi, yo = hy - 30 + bi, hy - 30 + bo
        if ex == 'sly' and sx < 0: yi, yo = hy - 36, hy - 38
        if ex == 'think' and sx > 0: yi, yo = hy - 44, hy - 40
        c.move_to(sx*10 + ox, yi); c.line_to(sx*40 + ox, yo); stroke(c, 7, TINTA)
    if oculos: _oculos(c, hy, ox)
    my = hy + 30
    if falando:
        h = 6 + 8*abs(math.sin(lt*14))
        c.save(); c.translate(ox, my); c.scale(1, h/12); c.arc(0, 0, 12, 0, 6.3); c.restore(); c.set_source_rgb(*TINTA); c.fill()
    elif boca == 'reta': c.move_to(-14 + ox, my); c.line_to(14 + ox, my); stroke(c, 4.5, TINTA)
    elif boca == 'sorriso': c.arc(ox, my - 12, 18, 0.35, math.pi - 0.35); stroke(c, 4.5, TINTA)
    elif boca == 'triste': c.arc(ox, my + 14, 16, math.pi + 0.5, 2*math.pi - 0.5); stroke(c, 4.5, TINTA)
    elif boca == 'brava': c.move_to(-16 + ox, my + 4); c.line_to(16 + ox, my - 2); stroke(c, 4.5, TINTA)
    elif boca == 'o': c.save(); c.translate(ox, my + 2); c.scale(1, 1.3); c.arc(0, 0, 10, 0, 6.3); c.restore(); c.set_source_rgb(*TINTA); c.fill()
    elif boca == 'malicia': c.move_to(-14 + ox, my + 2); c.curve_to(0 + ox, my + 6, 10 + ox, my + 2, 18 + ox, my - 8); stroke(c, 4.5, TINTA)
    elif boca == 'lado': c.move_to(-4 + ox, my + 2); c.line_to(16 + ox, my - 2); stroke(c, 4.5, TINTA)

def desenhar_palito(c, b, t, lt, seed=0):
    st = b['st']; s = b['s']
    x = b['x'] + b['anda']*lt
    andando = abs(b['anda']) > 1
    ph = lt*9.0 + seed
    bob = (abs(math.sin(ph))*7 if andando else math.sin(t*2.2 + seed)*2.5)
    c.save(); c.translate(x, b['y']); c.scale(s*(-1 if b['flip'] else 1), s)
    # sombra
    c.save(); c.scale(1, 0.18); c.arc(0, 0, 80, 0, 6.3); c.set_source_rgba(0, 0, 0, 0.22); c.fill(); c.restore()
    c.translate(0, -bob)
    # pernas
    hipy = -200
    for k, lado in ((0, -1), (1, 1)):
        if andando:
            th = 0.42*math.sin(ph + k*math.pi) + lado*0.05; kn = 0.55*max(0.0, math.sin(ph + k*math.pi + 1.3))
        else:
            th, kn = lado*0.13, 0.0
        _perna(c, lado*6, hipy, th, kn, lado)
    arms, pose_nome = _pose_at(b, lt)
    if pose_nome == 'wave' or (b['pose'] == 'wave' and not b['g']):
        arms = (arms[0], (arms[1][0], arms[1][1] + 0.35*math.sin(lt*10)))
    if andando and pose_nome == 'idle':
        sw = 0.35*math.sin(ph)
        arms = ((0.18 - sw, 0.25), (0.18 + sw, 0.25))
    roupa = st.get('roupa')
    shy = -335
    sxo = 30 if roupa else 0
    # tronco
    if roupa:
        _roupa(c, roupa[0], roupa[1], st.get('gravata'))
    else:
        c.move_to(0, -360); c.line_to(0, hipy); stroke(c, LW, TINTA)
    # pescoço + cabeça (os braços vêm depois, por cima do rosto)
    breath = math.sin(t*2.1 + seed)*1.5
    headx = math.sin(t*0.9 + seed)*2
    c.save(); c.translate(headx, breath)
    hy = -430
    if not roupa: c.move_to(0, -360); c.line_to(0, -362); stroke(c, LW, TINTA)
    cab = st.get('cabelo')
    if cab == 'longo': _cabelo(c, cab, st.get('cor_cabelo'), hy)
    ex = _expr_at(b, lt)
    blink = ((t + seed*1.37) % 3.4) < 0.12
    falando = any(a <= lt <= bb for a, bb in b['talk'])
    pele = hexc(st.get('pele', 'fbf6ec'))
    _rosto(c, hy, ex, blink, falando, lt, b.get('olhar', 0), pele, st.get('oculos', False))
    if st.get('bigode'):
        c.move_to(-24, hy + 20); c.curve_to(-10, hy + 12, 10, hy + 12, 24, hy + 20); stroke(c, 8, hexc(st.get('cor_cabelo', '2a1f1a')))
    if cab in ('curto', 'coque') and st.get('chapeu') is None: _cabelo(c, cab, st.get('cor_cabelo'), hy)
    if st.get('chapeu'): _chapeu(c, st['chapeu'], st.get('cor_chapeu'), hy)
    c.restore()
    # braços (o de trás e o da frente)
    _braco(c, -sxo, shy, arms[0][0], arms[0][1], -1)
    hx, hy_ = _braco(c, sxo, shy, arms[1][0], arms[1][1], 1)
    # item na mão da frente (desenhado por último)
    if b.get('item'):
        c.save(); c.translate(hx, hy_); b['item'](c, lt); c.restore()
    c.restore()

def ativar_palito():
    """Faz o draw_char do money_explainer desenhar bonecos palito quando o personagem vier de B()."""
    import money_explainer as ME
    if getattr(ME, '_palito_on', False): return
    orig = ME.draw_char
    def draw_char(c, ch, t, lt, seed):
        if ch.get('tipo') == 'palito': return desenhar_palito(c, ch, t, lt, seed % 7)
        return orig(c, ch, t, lt, seed)
    ME.draw_char = draw_char
    orig_hy = ME.head_y
    ME.head_y = lambda ch: head_y_p(ch) if ch.get('tipo') == 'palito' else orig_hy(ch)
    ME._palito_on = True
