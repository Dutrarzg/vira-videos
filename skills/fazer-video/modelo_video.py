# Modelo de video.py. Copie para a pasta do vídeo e escreva as cenas.
# Índices de frase (i0, i1) referem-se a timing.json[0] (lista única de frases).
# Tudo do kit vem do money_explainer: Shot, C, speech, qlist, flow, SETS
# e do engine: tag, stamp, icon, caption, bigword, card, counter, arrow_label, CAST, POSES, EXPR...
# Sets: 'apt', 'night', 'office', 'street', 'stage', 'dinner', 'plain', 'roof'
# moods: dusk, night, day, gold (ver MOODS em engine.py)
from money_explainer import *

P = 0  # parte única

def shots():
    L = []

    # cena 1: frases 0 a 1
    eu = C('you', 960, 1.3, pose='idle', g=[(0.3, 'present'), (2.4, 'idle')], talk=[(0.3, 2.3)])
    def o0(c, lt):
        tag(c, lt, 0.4, 1450, 300, "VOCÊ", "aos 25 anos")
        speech(c, lt, eu, 0.6, 3.0, "Será que dá certo?", dy=-170)
    L.append(Shot(P, 0, 1, 'apt', [eu], o0, bgargs=dict(mood='dusk')))

    # cena 2: frase 2
    def o1(c, lt):
        bigword(c, lt, 0.3, 960, 460, "A RESPOSTA", 90, (1, 0.86, 0.35))
    L.append(Shot(P, 2, 2, 'plain', [], o1, bgargs=dict(a='2e3a5a', b='0c1020')))

    return L
