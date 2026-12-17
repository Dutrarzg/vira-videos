# Jules Rimet — MODELO 2 "curiosidade rápida" (tela cheia, cortes a cada ~1,7s, legenda palavra a palavra)
# Visível por corte: x fx±304, y 0..1080. Legenda em y≈664 do mundo (meio da tela): evite texto ali.
import os
from money_explainer import *
from rapido import *
from props import *

registrar_elenco()
OUT = (1080, 1920)
render = make_render_rapido(os.path.dirname(os.path.abspath(__file__)))

N = dict(mood='night')

def shots():
    L = []
    def add(t, bg, chars=(), ov=None, **k): L.append(Corte(t[0], t[1], bg, chars, ov, **k))

    # 0 — 1970, três Copas (3 cortes)
    a, b, c3 = partes(0, 3)
    jog = C('jogador', 960, 1.15, pose='idle', g=[(0.4, 'up')], expr='happy')
    add(a, 'stage', [jog], lambda c, lt: tag(c, lt, 0.2, 960, 150, "1970", "Copa do México"), whoosh=True)
    jog2 = C('jogador', 960, 1.3, pose='up', expr='happy')
    add(b, 'stage', [jog2], lambda c, lt: taca(c, 960, head_y(jog2) - 50, 0.65, lt), zoom=(1.15, 1.3), focus=(960, 350))
    def o(c, lt):
        for i, x in enumerate((780, 960, 1140)):
            if lt > 0.15 + i*0.35: taca(c, x, 900, 0.75, lt)
        bigword(c, lt, 0.5, 960, 220, "3 COPAS", 80, (1, 0.86, 0.35))
    add(c3, 'plain', [], o, bgargs=dict(a='3a2a10', b='0e0a06'))

    # 1 — para sempre (2)
    a, b = partes(1, 2)
    add(a, 'plain', [], lambda c, lt: taca(c, 960, 980, 2.2, lt), bgargs=dict(a='3a2a10', b='0e0a06'), zoom=(1.0, 1.06))
    def o(c, lt):
        taca(c, 960, 1150, 2.6, lt); bigword(c, lt, 0.1, 960, 180, "PARA SEMPRE", 68, (1, 0.86, 0.35))
    add(b, 'plain', [], o, bgargs=dict(a='4a3a14', b='0e0a06'), zoom=(1.05, 1.12))

    # 2 — durou treze anos (1)
    (a,) = partes(2, 1)
    def o(c, lt):
        ano(c, lt, 0.05, 1.2, 960, 560, 1970, 1983, 150)
        tag(c, lt, 1.3, 960, 230, "13 ANOS")
    add(a, 'plain', [], o, bgargs=dict(a='2a2030', b='0a0810'), whoosh=True)

    # 3 — a noite do roubo (6)
    p = partes(3, 6)
    add(p[0], 'street', [], lambda c, lt: tag(c, lt, 0.2, 960, 170, "19 DE DEZEMBRO", "1983 · noite"), bgargs=N, whoosh=True)
    l1 = C('ladrao1', 850, 1.2, pose='idle', expr='angry'); l2 = C('ladrao2', 1080, 1.2, pose='hips', expr='angry', flip=True)
    add(p[1], 'street', [l1, l2], None, bgargs=N, zoom=(1.0, 1.1))
    vg = C('vigia', 960, 1.3, pose='up', expr='shock')
    add(p[2], 'street', [vg], lambda c, lt: tag(c, lt, 0.2, 960, 160, "O VIGIA"), bgargs=N, fx=960, zoom=(1.1, 1.2), focus=(960, 400))
    add(p[3], 'street', [], lambda c, lt: tag(c, lt, 0.2, 960, 130, "SEDE DA CBF", "Centro do Rio"), fg=predio, bgargs=dict(mood='night', lamps=False))
    def o(c, lt): arrow_label(c, lt, 0.1, 1080, 150, 1060, 300, "9º ANDAR")
    add(p[4], 'street', [], o, fg=predio, bgargs=dict(mood='night', lamps=False), zoom=(1.3, 1.5), focus=(960, 330))
    l1b = C('ladrao1', 860, 1.2, pose='idle', expr='sly'); l2b = C('ladrao2', 1070, 1.2, pose='point', expr='sly', flip=True)
    add(p[5], 'office', [l1b, l2b], lambda c, lt: tag(c, lt, 0.2, 960, 140, "SALA DO PRESIDENTE"), bgargs=N, fx=1000)

    # 4 — a original na vitrine (2)
    a, b = partes(4, 2)
    add(a, 'office', [], lambda c, lt: (vitrine(c, 960, 1000, 1.3, t=lt), tag(c, lt, 0.2, 960, 110, "A ORIGINAL")), bgargs=N, whoosh=True)
    add(b, 'office', [], lambda c, lt: (vitrine(c, 960, 1300, 2.0, t=lt), arrow_label(c, lt, 0.2, 960, 90, 900, 330, "vidro blindado")), bgargs=N, zoom=(1.0, 1.08))

    # 5 — a réplica no cofre (1)
    (a,) = partes(5, 1)
    add(a, 'office', [], lambda c, lt: (cofre(c, 960, 1000, 1.5), tag(c, lt, 0.2, 960, 160, "A RÉPLICA", "no cofre")), bgargs=N, whoosh=True)

    # 6 — moldura de madeira (2)
    a, b = partes(6, 2)
    add(a, 'office', [], lambda c, lt: vitrine(c, 960, 1300, 2.0, t=lt), bgargs=N, zoom=(1.0, 1.1), whoosh=True)
    def o(c, lt):
        vitrine(c, 960, 1300, 2.0, t=lt); bigword(c, lt, 0.1, 1150, 170, "MADEIRA", 56, (1, 0.7, 0.4))
    add(b, 'office', [], o, bgargs=N, zoom=(1.5, 1.6), focus=(1150, 300), fx=1050)

    # 7 — pé de cabra e fuga (3)
    a, b, c3 = partes(7, 3)
    add(a, 'plain', [], lambda c, lt: pe_de_cabra(c, 960, 800, 2.4, ang=-0.5 + 0.15*ease(lt/0.5)), bgargs=dict(a='3a2a2a', b='0c0808'), whoosh=True)
    r2 = C('ladrao2', 860, 1.2, pose='point', expr='angry')
    add(b, 'office', [r2], lambda c, lt: (vitrine(c, 1080, 1000, 1.0, vidro=False, com_taca=True, vidro_caido=True, t=lt), pe_de_cabra(c, 930, 820)), bgargs=N)
    r1 = C('ladrao1', 960, 1.25, pose='hold', expr='sly')
    add(c3, 'street', [r1], lambda c, lt: taca(c, 1035, 800, 0.5, lt), bgargs=N, zoom=(1.0, 1.12))

    # 8 — o arrombador (3)
    a, b, c3 = partes(8, 3)
    ar = C('arrombador', 960, 1.25, pose='cross', expr='angry')
    add(a, 'street', [ar], lambda c, lt: tag(c, lt, 0.2, 960, 150, "O ARROMBADOR"), bgargs=N, whoosh=True)
    ar2 = C('arrombador', 960, 1.35, pose='cross', expr='angry')
    add(b, 'street', [ar2], lambda c, lt: stamp(c, lt, 0.2, 960, 170, "RECUSOU", rot=-0.06), bgargs=N, zoom=(1.15, 1.25), focus=(960, 420))
    ar3 = C('arrombador', 850, 1.15, pose='point', expr='neutral'); po = C('policial', 1080, 1.15, pose='hold', expr='neutral', flip=True)
    add(c3, 'street', [ar3, po], lambda c, lt: tag(c, lt, 0.3, 960, 140, "ENTREGOU O GRUPO"), bgargs=N)

    # 9 — condenados (4)
    p = partes(9, 4)
    g = [C('ladrao1', 860, 1.1, expr='sad'), C('ladrao2', 1060, 1.1, expr='sad')]
    add(p[0], 'stage', g, lambda c, lt: stamp(c, lt, 0.15, 960, 150, "CONDENADOS", rot=-0.04), whoosh=True)
    bc = C('bancario', 960, 1.25, pose='cross', expr='neutral')
    add(p[1], 'stage', [bc], lambda c, lt: tag(c, lt, 0.15, 960, 150, "O MENTOR", "bancário"))
    add(p[2], 'stage', [C('ladrao1', 860, 1.15, expr='sad'), C('ladrao2', 1060, 1.15, expr='sad')], None, zoom=(1.1, 1.18))
    cm = C('comerciante', 960, 1.25, pose='hips', expr='neutral')
    add(p[3], 'stage', [cm], lambda c, lt: tag(c, lt, 0.15, 960, 150, "COMERCIANTE", "de ouro, argentino"))

    # 10 — versão da polícia: derretida (2)
    a, b = partes(10, 2)
    add(a, 'plain', [], lambda c, lt: (cadinho(c, 960, 950, lt), tag(c, lt, 0.15, 960, 150, "VERSÃO DA POLÍCIA")), bgargs=dict(a='3a1a10', b='0c0604'), whoosh=True)
    add(b, 'plain', [], lambda c, lt: (cadinho(c, 960, 1100, lt), bigword(c, lt, 0.05, 960, 260, "DERRETIDA", 72, (1, 0.7, 0.35))), bgargs=dict(a='4a2010', b='0c0604'), zoom=(1.05, 1.15))

    # 11 — negou / sem provas / não era ouro maciço (3)
    a, b, c3 = partes(11, 3)
    cm2 = C('comerciante', 960, 1.3, pose='shrug', expr='neutral')
    add(a, 'stage', [cm2], lambda c, lt: stamp(c, lt, 0.15, 960, 160, "NEGOU", rot=0.05), whoosh=True)
    add(b, 'plain', [], lambda c, lt: (icon(c, lt, 0.1, 960, 330, 'question', 2.0), bigword(c, lt, 0.3, 960, 950, "SEM PROVAS", 64)), bgargs=dict(a='2e3a5a', b='0c1020'))
    add(c3, 'plain', [], lambda c, lt: (taca(c, 960, 1000, 2.0, lt), tag(c, lt, 0.15, 960, 140, "NÃO ERA OURO MACIÇO")), bgargs=dict(a='3a2a10', b='0e0a06'))

    # 12 — nunca encontrada (1)
    (a,) = partes(12, 1)
    add(a, 'office', [], lambda c, lt: (vitrine(c, 960, 1000, 1.3, vidro=False, com_taca=False, t=lt), icon(c, lt, 0.1, 960, 580, 'question', 1.4)), bgargs=N, whoosh=True)

    # 13 — fecho (3)
    a, b, c3 = partes(13, 3)
    add(a, 'office', [], lambda c, lt: (cofre(c, 960, 1000, 1.5), tag(c, lt, 0.15, 960, 150, "A CÓPIA", "no cofre")), bgargs=N, whoosh=True)
    add(b, 'office', [], lambda c, lt: (vitrine(c, 960, 1000, 1.3, t=lt), tag(c, lt, 0.15, 960, 110, "A ORIGINAL", "na vitrine")), bgargs=N)
    def o(c, lt):
        cofre(c, 1110, 1000, 0.9); vitrine(c, 820, 1000, 1.0, t=lt)
    add(c3, 'office', [], o, bgargs=N, zoom=(1.12, 1.0))
    return L
