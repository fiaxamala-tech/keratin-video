# Монтажные листы: группа 1 (IMG_6180 «3 вопроса до кератина») и группа 2 (IMG_6183 «толщина волоса»), по 3 версии.
import sys
sys.path.insert(0, '/home/claude/g2')
from ed2 import *

PH87, PH88 = G2 + 'ph_6287.jpg', G2 + 'ph_6288.jpg'
IRON = ('6236', 56.2, 5.5, 420, 0, 1.0)       # утюжок на пряди
CONS = ('6179', 0.2, 3.6, 760, 360, 1.5)      # Катя с клиенткой, руки в волосах
VOL = ('6175', 0.4, 6.0, 470, 0, 1.0)          # волосы до (объём)
ROLL = ('6183', 35.2, 9.4, 620, 0, 1.0)        # катаем прядь между пальцами
BLOND = ('6277', 0.0, 4.6, 470, 0, 1.0)        # осветлённые концы


def A(n, a0, a1):
    return (n, a0, a1)


def T(tag, a, **k):
    return dict(kind='talk', tag=tag, a=a, **k)


def S(tag, a, bot, **k):
    return dict(kind='split', tag=tag, a=a, bot=bot, **k)


def CL(tag, a, v, **k):
    return dict(kind='close', tag=tag, a=a, v=v, split=k.pop('split', True), **k)


def PH(tag, img, dur, kb=(1.0, 1.08)):
    return dict(kind='photo', tag=tag, a=None, img=img, dur=dur, kb=kb)


# ---------- группа 1: 6180 ----------
h1, h2, h3 = A('6180', 1.5, 4.0), A('6180', 4.05, 5.15), A('6180', 5.2, 10.45)
q1, q2, q3 = A('6180', 17.9, 21.3), A('6180', 21.4, 28.35), A('6180', 28.3, 36.55)
q2a, q2b = A('6180', 21.4, 25.05), A('6180', 25.1, 28.35)
q3a, q3b = A('6180', 28.3, 33.1), A('6180', 33.12, 36.55)

G1A = [S('h1', h1, IRON), S('h2', h2, CONS), T('h3', h3, z=1.12), S('q1', q1, VOL), S('q2', q2, ROLL), S('q3', q3, BLOND),
       PH('final', PH88, 4.2)]
G1B = [CL('h1', h1, ('6236', 57.0)), T('h2', h2), T('h3', h3), T('q1', q1), T('q2a', q2a), CL('q2b', q2b, ('6183', 36.2)),
       T('q3', q3), PH('final', PH87, 3.4, (1.06, 1.0))]
G1C = [CL('h1', h1, ('6236', 59.0)), CL('h2', h2, ('6179', 0.4), cx=560, cy=900, z=1.25), T('h3', h3), T('q1', q1), T('q2a', q2a),
       CL('q2b', q2b, ('6183', 38.0)), T('q3a', q3a), CL('q3b', q3b, ('6277', 0.3)), PH('final', PH88, 3.4, (1.12, 1.02))]

# ---------- группа 2: 6183 ----------
g_hook, g_why, g_any = A('6183', 2.85, 4.95), A('6183', 5.45, 8.35), A('6183', 9.0, 17.35)
g_weak = A('6183', 18.0, 23.75)
g_take, g_roll = A('6183', 23.8, 27.15), A('6183', 27.4, 30.6)
g_thin, g_thin2 = A('6183', 53.25, 57.45), A('6183', 57.45, 62.95)
g_mid, g_thick = A('6183', 75.15, 83.85), A('6183', 84.25, 92.15)
g_or1, g_end = A('6183', 93.2, 100.2), A('6183', 100.25, 105.05)
g_end2 = A('6183', 100.65, 105.05)

G2A = [CL('hook', g_hook, ('6183', 35.4), split=False), T('why', g_why), T('any', g_any), T('take', g_take),
       CL('roll', g_roll, ('6183', 37.6), split=False), S('thin', A('6183', 53.25, 62.95), ROLL), S('mid', g_mid, ROLL),
       S('thick', g_thick, ROLL), T('end', g_end2, hard=True), PH('final', PH87, 4.2)]
G2B = [S('hook', g_hook, ROLL), T('why', g_why), T('take', g_take), CL('roll', g_roll, ('6183', 37.6), split=False),
       S('thin', A('6183', 53.25, 62.95), ROLL), S('mid', g_mid, ROLL), S('thick', g_thick, ROLL), T('end', g_end2, hard=True),
       PH('final', PH88, 3.2, (1.0, 1.1))]
ROLLF = ('6183', 35.2, 9.4, 0, 0, 1.0, 1920)
G2C = [dict(kind='closeloop', tag='or1', a=g_or1, bot=ROLLF), T('end', g_end), T('hook', g_hook), T('why', g_why), T('take', g_take),
       CL('roll', g_roll, ('6183', 37.6), split=False), CL('thin', g_thin, ('6183', 40.3), split=False), T('thin2', g_thin2),
       T('mid', g_mid), dict(kind='closeloop', tag='thick', a=g_thick, bot=ROLLF), PH('final', PH87, 3.2, (1.1, 1.0))]

ALL = dict(g1a=G1A, g1b=G1B, g1c=G1C, g2a=G2A, g2b=G2B, g2c=G2C)
MUS = dict(g1a='m1', g1b='m2', g1c='m3', g2a='m2', g2b='m3', g2c='m1')
ZO = dict(g1a=(1.0, 1.2), g1b=(1.12, 1.0, 1.24), g1c=(1.0, 1.25), g2a=(1.0, 1.22), g2b=(1.15, 1.0), g2c=(1.0, 1.28))

if __name__ == '__main__':
    if sys.argv[1] == 'edges':
        edge_check(list(ALL.values()))
    else:
        for k in sys.argv[1:]:
            m = build(ALL[k], k, music=G2 + MUS[k] + '.wav', zooms=ZO[k])
            print('==', k); show(m)
