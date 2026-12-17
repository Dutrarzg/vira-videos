# Demonstração do boneco palito no modelo "curiosidade rápida" (sem narração).
import os
from money_explainer import *
from rapido import *
from props import *
from palito import B, ativar_palito, head_y_p

ativar_palito()
OUT = (1080, 1920)
render = make_render_rapido(os.path.dirname(os.path.abspath(__file__)))

POLICIA = dict(chapeu='policia', roupa=('uniforme', '3a5a8a'), bigode=True)
LADRAO = dict(chapeu='gorro', roupa=('camisa', '2a2a30'))
BANQUEIRO = dict(chapeu='cartola', roupa=('terno', '2e2e3a'), gravata='a8322c', bigode=True)
REI = dict(chapeu='coroa', roupa=('vestido', '8a2a3a'), bigode=True)
MULHER = dict(cabelo='longo', cor_cabelo='6a3a22', roupa=('vestido', 'c45a6a'))
DETETIVE = dict(chapeu='fedora', roupa=('terno', '6a5a4a'), gravata='3a3a3a')

def shots():
    L = []
    T = [0, 1.9, 3.5, 5.2, 6.9, 8.6, 10.5]
    def add(i, bg, chars=(), ov=None, **k): L.append(Corte(T[i], T[i + 1], bg, chars, ov, **k))

    p = B(POLICIA, x=700, s=1.3, anda=170, expr='neutral')
    add(0, 'street', [p], lambda c, lt: tag(c, lt, 0.3, 960, 150, "BONECO PALITO", "animado"), bgargs=dict(mood='day'))

    p2 = B(POLICIA, x=960, s=1.5, pose='idle', g=[(0.2, 'point')], expr='angry', talk=[(0.3, 1.4)])
    add(1, 'street', [p2], lambda c, lt: stamp(c, lt, 0.5, 960, 150, "PARADO!", rot=-0.05), bgargs=dict(mood='day'), zoom=(1.1, 1.2), focus=(960, 420))

    l = B(LADRAO, x=1150, s=1.35, pose='run', anda=-240, expr='sly',
          item=lambda c, lt: taca(c, 0, 30, 0.38, lt))
    add(2, 'street', [l], None, bgargs=dict(mood='night'))

    bq = B(BANQUEIRO, x=960, s=1.45, pose='idle', g=[(0.15, 'up')], expr='neutral', e=[(0.15, 'shock')])
    add(3, 'office', [bq], lambda c, lt: bigword(c, lt, 0.3, 960, 170, "ROUBADO?!", 70, (1, 0.75, 0.4)), bgargs=dict(mood='night'))

    r = B(REI, x=800, s=1.1, pose='wave', expr='happy', talk=[(0.1, 1.2)])
    m = B(MULHER, x=1120, s=1.05, pose='idle', g=[(0.5, 'facepalm')], expr='neutral', e=[(0.5, 'sad')], flip=True)
    add(4, 'stage', [r, m], None)

    d = B(DETETIVE, x=960, s=1.45, pose='think', expr='think', e=[(1.0, 'happy')], g=[(1.0, 'point')])
    add(5, 'office', [d], lambda c, lt: icon(c, lt, 0.2, 1120, 250, 'question', 1.2, t1=0.95), bgargs=dict(mood='day'), zoom=(1.0, 1.1))
    return L
