# O homem que sequestrou um avião e pulou com o dinheiro — modelo 2 (curiosidade rápida), boneco palito.
import os, math
from money_explainer import *
from rapido import *
from props import *
from palito import B, ativar_palito, desenhar_palito
from cenarios import registrar_cenarios

ativar_palito(); registrar_cenarios()
OUT = (1080, 1920)
render = make_render_rapido(os.path.dirname(os.path.abspath(__file__)))

COOPER = dict(roupa=('terno', '2a2a30'), gravata='111111', oculos=True, cabelo='curto', cor_cabelo='1e1a18')
COMIS = dict(cabelo='coque', cor_cabelo='6a3a22', roupa=('vestido', '3a6ab0'))
AGENTE = dict(chapeu='fedora', cor_chapeu='3a3a40', roupa=('terno', '4a4a52'), gravata='2a3a6a')
MENINO = dict(chapeu='bone', cor_chapeu='c43a3a', roupa=('camisa', 'e8b83a'))
PASS = [dict(cabelo='curto', roupa=('camisa', '8a6a4a')), dict(cabelo='longo', cor_cabelo='3a2a1a', roupa=('vestido', '6a8a5a')),
        dict(chapeu='fedora', roupa=('terno', '6a5a4a')), dict(cabelo='coque', cor_cabelo='c8c8c8', roupa=('vestido', 'a05a6a'))]
AM = (1, 0.86, 0.35); VERM = (1, 0.45, 0.4)

_bw = bigword
def caber(c, txt, size, maxw=520):
    while size > 30:
        font(c, size)
        if c.text_extents(txt).width <= maxw: break
        size -= 4
    return size
def bigword(c, t, t0, x, y, txt, size=84, col=(1, 1, 1), rot=-0.03, t1=None):
    return _bw(c, t, t0, x, y, txt, caber(c, txt, size), col, rot, t1)

def com_maleta(c, lt): maleta(c, 0, 84, 0.42)
def com_maleta_aberta(c, lt): maleta(c, 0, 140, 0.42, aberta=True, t=lt)
def com_bilhete(c, lt): bilhete(c, 20, -10, 0.32, rot=-0.3)
def pa(c, lt):
    c.save(); c.rotate(0.25*math.sin(lt*7))
    c.move_to(0, -40); c.line_to(30, 170); stroke(c, 9, hexc('6a4a2e'))
    poly(c, [(8, 160), (62, 172), (50, 246), (-2, 232)]); fs(c, hexc('8a8a92'), 4)
    c.restore()

def passagem(c, lt):
    k = pop(lt, 0.05)
    c.save(); c.translate(960, 880); c.scale(max(k, 0.01), max(k, 0.01)); c.rotate(-0.06)
    rrect(c, -280, -150, 560, 300, 18); fs(c, hexc('f4efe0'), 5)
    c.rectangle(-280, -150, 560, 70); c.set_source_rgba(*hexc('2a4a8a')); c.fill()
    text_c(c, "PORTLAND  -  SEATTLE", 0, -102, 40, (1, 1, 1))
    for k2 in range(4): c.move_to(-240, -20 + k2*36); c.line_to(120, -20 + k2*36); stroke(c, 4, (0, 0, 0, 0.3))
    c.restore()
    stamp(c, lt, 0.5, 960, 250, "SÓ IDA", rot=-0.08, size=64)

def queda(c, lt, x0=960, y0=820):
    y = y0 + lt*70; x = x0 + 30*math.sin(lt*1.3)
    s = 0.62
    paraquedas_aberto(c, x, y - 453*s, 0.6, lt)
    desenhar_palito(c, B(COOPER, x=x, s=s, pose='up', y=y), lt, lt)

def shots():
    L = []
    def add(t, bg, chars=(), ov=None, **k): L.append(Corte(t[0], t[1], bg, chars, ov, **k))
    P = partes

    # 0 — 1971, terno escuro, passagem só de ida Portland → Seattle
    p = P(0, 4)
    add(p[0], 'ceu', [], lambda c, lt: (aviao(c, 900 + lt*50, 860, 0.42), ano(c, lt, 0.05, 0.9, 960, 250, 1960, 1971)),
        bgargs=dict(mood='dusk'), whoosh=True)
    add(p[1], 'aeroporto', [B(COOPER, x=780, s=1.3, anda=110, item=com_maleta)], None, bgargs=dict(mood='dusk'))
    add(p[2], 'plain', [], passagem, bgargs=dict(a='2e3a5a', b='0c1020'))
    add(p[3], 'plain', [], lambda c, lt: mapa_seta(c, lt, 0.1, (960, 900), (960, 300), "PORTLAND", "SEATTLE"),
        bgargs=dict(a='2a4a3a', b='0c1a14'))
    # 1 — "Dan Cooper"
    add(P(1, 1)[0], 'aeroporto', [B(COOPER, x=960, s=1.4, expr='sly', item=com_maleta)],
        lambda c, lt: tag(c, lt, 0.15, 960, 170, "DAN COOPER", "o nome que ele deu"), bgargs=dict(mood='dusk'),
        zoom=(1.25, 1.4), focus=(960, 430), whoosh=True)
    # 2 — bilhete para a comissária: bomba
    p = P(2, 3)
    add(p[0], 'cabine', [B(COOPER, x=830, s=1.25, pose='present', item=com_bilhete),
                         B(COMIS, x=1110, s=1.2, flip=True)], None, whoosh=True)
    add(p[1], 'plain', [], lambda c, lt: (bilhete(c, 960, 880, 1.25 * pop(lt, 0.0) + 0.01),
                                          bigword(c, lt, 0.4, 960, 220, "BOMBA", 120, VERM)),
        bgargs=dict(a='4a2028', b='12080a'))
    add(p[2], 'cabine', [B(COMIS, x=960, s=1.35, expr='shock', pose='idle', g=[(0.1, 'up')])], None,
        zoom=(1.2, 1.35), focus=(960, 450))
    # 3 — maleta com fios e cilindros vermelhos
    p = P(3, 2)
    add(p[0], 'plain', [], lambda c, lt: maleta(c, 960, 1010, 1.55, aberta=lt > 0.25, t=lt),
        bgargs=dict(a='3a2a2a', b='100808'), whoosh=True, zoom=(1.0, 1.12), focus=(960, 800))
    add(p[1], 'cabine', [B(COOPER, x=820, s=1.25, pose='hold', expr='sly', item=com_maleta_aberta),
                         B(COMIS, x=1110, s=1.2, flip=True, expr='worried')], None)
    # 4 — 200 mil dólares e 4 paraquedas
    p = P(4, 2)
    add(p[0], 'plain', [], lambda c, lt: (notas_voando(c, lt, 960, 860, 14, 300), bigword(c, lt, 0.1, 960, 220, "US$ 200 MIL", 110, AM)),
        bgargs=dict(a='2a4a2a', b='0a180a'), whoosh=True)
    def para4(c, lt):
        for i, x in enumerate((735, 885, 1035, 1185)):
            if lt > 0.15 + i*0.18: paraquedas_mochila(c, x, 960, 1.1*pop(lt, 0.15 + i*0.18) + 0.01)
        bigword(c, lt, 0.05, 960, 220, "4 PARAQUEDAS", 90, (1, 1, 1))
    add(p[1], 'plain', [], para4, bgargs=dict(a='3a3a2a', b='14140c'))
    # 5 — Seattle: recebeu tudo e liberou os passageiros
    p = P(5, 2)
    add(p[0], 'aeroporto', [], lambda c, lt: (aviao(c, 960, 820, 0.55), icon(c, lt, 0.2, 860, 300, 'bag', 1.3),
                                               tag(c, lt, 0.1, 1080, 170, "SEATTLE")),
        bgargs=dict(mood='night'), whoosh=True)
    add(p[1], 'aeroporto', [B(PASS[i], x=880 + i*130, s=0.95, anda=-140, flip=True, expr='worried', y=1035) for i in range(4)],
        None, bgargs=dict(mood='night'), fx=900)
    # 6 — decolou de novo, baixo e devagar
    p = P(6, 2)
    add(p[0], 'aeroporto', [], lambda c, lt: aviao(c, 700 + lt*260, 880 - lt*90, 0.5, ang=-0.14), bgargs=dict(mood='night'), whoosh=True)
    add(p[1], 'ceu', [], lambda c, lt: (aviao(c, 760 + lt*110, 560, 0.5), bigword(c, lt, 0.1, 960, 200, "BAIXO E DEVAGAR", 80, AM)),
        bgargs=dict(mood='night', chao=True))
    # 7 — abriu a escada traseira e pulou
    p = P(7, 2)
    add(p[0], 'ceu', [], lambda c, lt: aviao(c, 1260, 380, 0.9, escada=ease(lt/1.0)), bgargs=dict(mood='night'),
        fx=900, whoosh=True, zoom=(1.0, 1.1), focus=(840, 500))
    add(p[1], 'ceu', [], lambda c, lt: queda(c, lt), bgargs=dict(mood='night', chao=True))
    # 8 — nunca mais foi visto
    add(P(8, 1)[0], 'floresta', [], lambda c, lt: icon(c, lt, 0.15, 960, 300, 'question', 1.6), bgargs=dict(mood='night'),
        whoosh=True, zoom=(1.0, 1.1))
    # 9 — erro da imprensa: Dê Bê Cooper
    p = P(9, 3)
    add(p[0], 'plain', [], lambda c, lt: jornal(c, 960, 560, 0.95*pop(lt, 0.0) + 0.01, "D. B. COOPER"),
        bgargs=dict(a='4a4a4a', b='161616'), whoosh=True)
    def nome(c, lt):
        bigword(c, lt, 0.05, 960, 280, "DAN COOPER", 96, (1, 1, 1), rot=0)
        if lt > 0.6:
            k = ease((lt - 0.6)/0.3); c.move_to(700, 270); c.line_to(700 + 520*k, 270); stroke(c, 12, hexc('d83a3a'))
        bigword(c, lt, 1.0, 960, 930, "D. B. COOPER", 110, AM, rot=0)
    add(p[1], 'plain', [], nome, bgargs=dict(a='2e3a5a', b='0c1020'))
    add(p[2], 'aeroporto', [B(COOPER, x=960, s=1.35, pose='shrug', expr='sly')], None, bgargs=dict(mood='dusk'),
        zoom=(1.1, 1.2), focus=(960, 500))
    # 10 — FBI investigou suspeito atrás de suspeito
    p = P(10, 2)
    add(p[0], 'office', [B(AGENTE, x=760, s=1.2, pose='think', expr='think')], lambda c, lt: quadro_suspeitos(c, 960, 330, lt),
        bgargs=dict(mood='night'), whoosh=True)
    add(p[1], 'office', [B(AGENTE, x=960, s=1.35, pose='facepalm', expr='sad')],
        lambda c, lt: bigword(c, lt, 0.1, 960, 200, "DÉCADAS", 100, AM), bgargs=dict(mood='night'), zoom=(1.1, 1.2), focus=(960, 500))
    # 11 — 1980: menino de 8 anos acha US$ 5.800 na beira do rio; números de série batem
    p = P(11, 6)
    add(p[0], 'plain', [], lambda c, lt: ano(c, lt, 0.05, 0.9, 960, 300, 1971, 1980), bgargs=dict(a='2a4a5a', b='0a1820'), whoosh=True)
    add(p[1], 'rio', [B(MENINO, x=900, s=0.95, pose='hold', item=pa)], lambda c, lt: tag(c, lt, 0.1, 1050, 170, "8 ANOS"))
    add(p[2], 'rio', [B(MENINO, x=860, s=1.0, pose='up', expr='shock')],
        lambda c, lt: [nota(c, 1080 + i*40, 1010 - i*14, 0.55, 0.2 - i*0.25, True) for i in range(3)], fx=960)
    add(p[3], 'plain', [], lambda c, lt: [nota(c, 900 + i*60, 860 + i*40, 1.5, -0.25 + i*0.22, True) for i in range(3)],
        bgargs=dict(a='d8c08a', b='8a7040'), zoom=(1.0, 1.15), focus=(960, 900))
    add(p[4], 'plain', [], lambda c, lt: (notas_voando(c, lt, 960, 880, 10, 260, podre=True), bigword(c, lt, 0.05, 960, 220, "US$ 5.800", 120, AM)),
        bgargs=dict(a='2a4a2a', b='0a180a'))
    def confere(c, lt):
        nota(c, 810, 870, 0.95, -0.05, True); nota(c, 1110, 870, 0.95, 0.05)
        text_c(c, "=", 960, 880, 90, (1, 1, 1))
        tag(c, lt, 0.1, 960, 200, "NÚMEROS DE SÉRIE", "iguais aos do resgate")
        stamp(c, lt, 0.9, 960, 1000, "CONFERE", rot=-0.06, size=54)
    add(p[5], 'plain', [], confere, bgargs=dict(a='3a3a2a', b='14140c'))
    # 12 — 2016: FBI encerra sem saber quem era
    p = P(12, 3)
    add(p[0], 'plain', [], lambda c, lt: ano(c, lt, 0.05, 0.9, 960, 300, 1980, 2016), bgargs=dict(a='2a2a4a', b='0a0a18'), whoosh=True)
    add(p[1], 'office', [B(AGENTE, x=960, s=1.3, pose='sad', expr='sad')], lambda c, lt: stamp(c, lt, 0.3, 960, 210, "ENCERRADO", size=70),
        bgargs=dict(mood='night'))
    add(p[2], 'floresta', [B(COOPER, x=960, s=1.3, pose='cross', expr='sly')],
        lambda c, lt: bigword(c, lt, 0.1, 960, 190, "QUEM ERA ELE?", 90, AM), bgargs=dict(mood='night'), zoom=(1.05, 1.18), focus=(960, 480))
    # 13 — a trava na escada traseira
    p = P(13, 4)
    add(p[0], 'ceu', [], lambda c, lt: aviao(c, 760 + lt*110, 560, 0.5), bgargs=dict(mood='day'), whoosh=True)
    add(p[1], 'ceu', [], lambda c, lt: (aviao(c, 1260, 380, 0.9, aleta=True, destaque=ease(lt/0.6)),
                                         arrow_label(c, lt, 0.4, 1080, 150, 865, 455, "TRAVA")),
        bgargs=dict(mood='day'), fx=900)
    add(p[2], 'plain', [], lambda c, lt: (aviao(c, 1840, 300, 2.0, aleta=True, destaque=0.5 + 0.5*math.sin(lt*5)),
                                           bigword(c, lt, 0.3, 960, 930, "NÃO ABRE EM VOO", 84, (1, 1, 1))),
        bgargs=dict(a='2e3a5a', b='0c1020'))
    add(p[3], 'ceu', [], lambda c, lt: (aviao(c, 700 + lt*120, 520, 0.55, aleta=True), icon(c, lt, 0.2, 960, 880, 'lock', 1.2)),
        bgargs=dict(mood='day'))
    # 14 — "aleta Cooper"
    add(P(14, 1)[0], 'plain', [B(COOPER, x=960, s=1.3, pose='hips', expr='sly')],
        lambda c, lt: bigword(c, lt, 0.1, 960, 190, "ALETA COOPER", 100, AM), bgargs=dict(a='3a2a4a', b='140c18'),
        whoosh=True, zoom=(1.0, 1.12), focus=(960, 500))
    return L
