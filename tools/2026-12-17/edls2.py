# Монтажные листы v2 (решение Кати 17.12 вечер): ВСЕ версии — формат «Катя + работа» (сплит),
# в конце — фото-финал и 1,5 с зелёная плашка «Кератин Эксперт». Версии отличаются хуками, оформлением и деталями.
import sys
sys.path.insert(0, '/home/claude/g2')
from edls import *   # A(), исходники, куски речи

IRON2 = ('6236', 58.6, 5.0, 420, 0, 1.0)
APPLY = ('6205', 3.0, 9.0, 300, 0, 1.0)
APPLY2 = ('6205', 9.5, 6.0, 280, 0, 1.0)
CONS2 = ('6179', 3.8, 5.0, 700, 300, 1.4)
VOL2 = ('6175', 3.0, 4.5, 560, 120, 1.2)
ROLL2 = ('6183', 38.0, 6.6, 600, 60, 1.12)
BLOND2 = ('6277', 0.4, 4.0, 380, 100, 1.15)
END = lambda img: dict(kind='photo', tag='endcard', a=None, img=img, dur=1.5, kb=(1.0, 1.02))


def SP(tag, a, bot, **k):
    return dict(kind='split', tag=tag, a=a, bot=bot, **k)


G1A = [SP('h1', h1, IRON), SP('h2', h2, CONS), SP('h3', h3, APPLY), SP('q1', q1, VOL), SP('q2', q2, ROLL), SP('q3', q3, BLOND),
       PH('final', PH88, 4.2), END(PH88)]
G1B = [SP('h1', h1, IRON2), SP('h2', h2, CONS2), SP('h3', h3, APPLY2), SP('q1', q1, VOL2), SP('q2', q2, ROLL2), SP('q3', q3, BLOND2),
       PH('final', PH87, 3.6, (1.06, 1.0)), END(PH87)]
G1C = [SP('h1', h1, IRON), SP('h2', h2, CONS2), SP('h3', h3, ROLL2), SP('q1', q1, VOL2), SP('q2', q2, ROLL), SP('q3', q3, BLOND2),
       PH('final', PH88, 3.6, (1.12, 1.02)), END(PH88)]

g_take2 = A('6183', 23.8, 30.6)
G2A = [SP('hook', g_hook, ROLL), SP('why', g_why, APPLY), SP('any', g_any, IRON), SP('take', g_take, ROLL2), SP('roll', g_roll, ROLL),
       SP('thin', A('6183', 53.25, 62.95), ROLL), SP('mid', g_mid, ROLL2), SP('thick', g_thick, ROLL), dict(T('end', g_end2, hard=True), kind='split', bot=IRON2),
       PH('final', PH87, 4.2), END(PH87)]
G2B = [SP('hook', g_hook, ROLL2), SP('why', g_why, IRON2), SP('take', g_take, APPLY), SP('roll', g_roll, ROLL),
       SP('thin', A('6183', 53.25, 62.95), ROLL2), SP('mid', g_mid, ROLL), SP('thick', g_thick, ROLL2),
       dict(T('end', g_end2, hard=True), kind='split', bot=IRON), PH('final', PH88, 3.4, (1.0, 1.1)), END(PH88)]
G2C = [SP('or1', g_or1, ROLL), SP('end', g_end, IRON), SP('hook', g_hook, ROLL2), SP('why', g_why, APPLY2), SP('take', g_take, ROLL),
       SP('roll', g_roll, ROLL2), SP('thin', A('6183', 53.25, 62.95), ROLL), SP('mid', g_mid, ROLL2), SP('thick', g_thick, ROLL),
       PH('final', PH87, 3.4, (1.1, 1.0)), END(PH87)]

ALL2 = dict(g1a=G1A, g1b=G1B, g1c=G1C, g2a=G2A, g2b=G2B, g2c=G2C)

if __name__ == '__main__':
    for k in sys.argv[1:]:
        m = build(ALL2[k], k, music=G2 + MUS[k] + '.wav', zooms=ZO[k])
        print('==', k, round(m['dur'], 2))
