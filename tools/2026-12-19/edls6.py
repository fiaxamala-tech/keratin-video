# Январь: G5–G9 (6181-1, 6181-2, 6182, 6184 ⭐, 6186-1). Формат «Катя + работа».
import sys
sys.path.insert(0, '/home/claude/g2')
from edls5 import *
J1 = ('6189', 3.0, 5.0, 620, 0, 1.0)      # баночки, руки
J2 = ('6189', 12.0, 5.0, 620, 0, 1.0)
POUR = ('6189', 55.0, 4.0, 560, 0, 1.0)
J3 = ('6189', 28.0, 5.0, 600, 0, 1.0)
MIX = ('6189', 74.0, 8.0, 640, 0, 1.0)

# 6181/6182: Катя и клиентка в одном кадре → сверху Катя, снизу крупно руки на голове клиентки из ТОГО ЖЕ кадра
TK = (1.0, 540, 960, 120)
def D(tag, a, bz=(1.8, 560, 1050, 480), **k):
    return dict(kind='dual', tag=tag, a=a, tz=TK, bz=bz, **k)
BZ_B, BZ_C = (1.6, 600, 1000, 420), (2.0, 540, 1080, 560)
BLOND3 = ('6277', 0.4, 4.0, 380, 100, 1.15)
RESB = ('6273', 1.0, 4.0, 480, 0, 1.0)

# ---------- G5: 6181-1 отступ по бугоркам + пушок ----------
q1, q2 = A('6181', 1.15, 4.85), A('6181', 7.52, 10.95)
hat1, hat2, usual = A('6181', 13.1, 17.2), A('6181', 22.1, 26.95), A('6181', 27.2, 30.75)
fz1, fz2, imp = A('6181', 55.7, 59.5), A('6181', 59.7, 71.95), A('6181', 72.2, 76.1)
def g5(bz):
    return [D('q', q1, bz), D('q', q2, bz, hard=True), D('hat', hat1, bz), D('hat', hat2, bz), D('usual', usual, bz),
            D('fuzz', fz1, bz), D('fuzz', fz2, bz), D('imp', imp, bz)]
G5A = g5((1.8, 560, 1050, 480)) + [FIN(RES1), END(PH88)]
G5B = g5(BZ_B) + [FIN(RES2), END(PH87)]
G5C = g5(BZ_C) + [FIN(RES1, 3.0), END(PH88)]

# ---------- G6: 6181-2 было осветление ----------
o_q, o_ans, o_why, o_not = A('6181', 78.6, 83.05), A('6181', 83.3, 85.3), A('6181', 85.3, 98.45), A('6181', 98.8, 100.65)
G6A = [D('q', o_q), D('ans', o_ans, exact=True), dict(kind='split', tag='why', a=o_why, bot=BLOND3, tz=TK), D('not', o_not), FIN(RES1), END(PH88)]
G6B = [D('q', o_q, BZ_B), D('ans', o_ans, BZ_B, exact=True), D('why', o_why, BZ_B), D('not', o_not, BZ_B), FIN(RES2), END(PH87)]
G6C = [D('q', o_q, BZ_C), D('ans', o_ans, BZ_C, exact=True), dict(kind='split', tag='why', a=o_why, bot=BLOND, tz=TK), D('not', o_not, BZ_C), FIN(RES1, 3.0), END(PH88)]

# ---------- G7: 6182 длительный эффект или комфорт ----------
c_a, c_b, c_c, c_d = A('6182', 2.8, 26.4), A('6182', 48.7, 63.95), A('6182', 64.55, 68.65), A('6182', 69.4, 79.4)
def g7(bz):
    return [D('a', c_a, bz, hard=True), D('b', c_b, bz, exact=True), D('c', c_c, bz, exact=True), D('d', c_d, bz)]
G7A = g7((1.8, 560, 1050, 480)) + [FIN(RES1), END(PH88)]
G7B = g7(BZ_B) + [FIN(RES2), END(PH87)]
G7C = g7(BZ_C) + [FIN(RES1, 3.0), END(PH88)]

# ---------- G8: 6184 ⭐ Пластика (продажа) ----------
# ВНИМАНИЕ: кадры 6189 (миска с логотипом другого бренда) не используем — перебивки работы и результата
TP = (1.8, 500, 700, 150)
TPA = (1.8, 400, 700, 150)      # в начале 6184 Катя стоит левее
def P(tag, a, bot, **k):
    k.setdefault('tz', TP)
    return SP(tag, a, bot, **k)
p_a, p_sh, p_af, p_fx = A('6184', 9.85, 16.6), A('6184', 27.4, 42.2), A('6184', 42.6, 46.8), A('6184', 51.0, 53.45)
p_pl, p_r2, p_lg = A('6184', 54.2, 76.95), A('6184', 88.45, 95.75), A('6184', 96.42, 101.5)
G8A = [P('a', p_a, APPLY, exact=True, tz=TPA), P('shine', p_sh, HOT1), P('afro', p_af, HOT2), P('fix', p_fx, IRON2), P('plast', p_pl, BLOND),
       P('rich', p_r2, APPLY2, exact=True), P('long', p_lg, RESB, exact=True), FIN(RES1), END(PH88)]
G8B = [P('a', p_a, APPLY2, exact=True, tz=TPA), P('shine', p_sh, HOT2), P('afro', p_af, HOT3), P('fix', p_fx, HOT1), P('plast', p_pl, BLOND2),
       P('rich', p_r2, APPLY, exact=True), P('long', p_lg, RESB, exact=True), FIN(RES2), END(PH87)]
G8C = [P('a', p_a, HOT3, exact=True, tz=TPA), P('plast', p_pl, BLOND), P('rich', p_r2, APPLY, exact=True), P('long', p_lg, RESB, exact=True),
       FIN(RES1, 3.0), END(PH88)]

# ---------- G9: 6186-1 можно без активатора + любимый мастер ----------
a_a, a_b, a_c = A('6186', 1.7, 8.85), A('6186', 9.9, 15.35), A('6186', 41.3, 56.45)
G9A = [P('a', a_a, APPLY), P('b', a_b, APPLY2), P('c', a_c, HOT1), FIN(RES1), END(PH88)]
G9B = [P('a', a_a, HOT2), P('b', a_b, APPLY), P('c', a_c, APPLY2), FIN(RES2), END(PH87)]
G9C = [P('a', a_a, APPLY2), P('b', a_b, HOT3), P('c', a_c, APPLY), FIN(RES1, 3.0), END(PH88)]

ALL6 = {f'g{n}{v}': globals()[f'G{n}{v.upper()}'] for n in range(5, 10) for v in 'abc'}
MUS6 = {k: ('m1', 'm2', 'm3')[i % 3] for i, k in enumerate(ALL6)}

if __name__ == '__main__':
    if sys.argv[1] == 'edges':
        edge_check([ALL6[k] for k in sys.argv[2:]])
    else:
        for k in sys.argv[1:]:
            m = build(ALL6[k], k, music=G2 + MUS6[k] + '.wav')
            print('==', k, round(m['dur'], 2)); show(m)
