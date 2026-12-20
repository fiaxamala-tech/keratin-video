# Январь: G10–G12 (6186-2 Extra Gloss + Keratin Aid, 6186-3 S+S + реконструкция + коллаген, 6188 отступ и температура).
# Формат «Катя + работа»: сверху Катя рассказывает, снизу действие (b-roll из других видео или крупно руки из того же кадра).
# Кадры 6189 (миска с логотипом другого бренда) не используем.
import sys
sys.path.insert(0, '/home/claude/g2')
from edls6 import *

TPA = (1.8, 400, 700, 150)          # 6186: Катя стоит с баночками, лицо левее центра
def P7(tag, a, bot, **k):
    k.setdefault('tz', TPA)
    return SP(tag, a, bot, **k)

# ---------- G10: 6186-2 Extra Gloss + Keratin Aid — всегда ----------
e_eg, e_all, e_must = A('6186', 56.6, 61.48), A('6186', 61.7, 66.72), A('6186', 67.3, 68.0)
e_aid, e_smell = A('6186', 68.18, 71.56), A('6186', 71.76, 77.6)
G10A = [P7('eg', e_eg, APPLY), P7('all', e_all, HOT1), P7('all', e_must, HOT1, exact=True), P7('aid', e_aid, APPLY2),
        P7('smell', e_smell, HOT2), FIN(RES1), END(PH88)]
G10B = [P7('eg', e_eg, HOT3), P7('all', e_all, APPLY), P7('all', e_must, APPLY, exact=True), P7('aid', e_aid, HOT1),
        P7('smell', e_smell, HOT4), FIN(RES2), END(PH87)]
G10C = [P7('eg', e_eg, APPLY2), P7('all', e_all, HOT2), P7('all', e_must, HOT2, exact=True), P7('aid', e_aid, APPLY),
        P7('smell', e_smell, HOT3), FIN(RES1, 3.0), END(PH88)]

# ---------- G11: 6186-3 S+S + реконструкция Hair Repair (+ коллаген) ----------
r_ss, r_rec, r_sh = A('6186', 87.54, 92.6), A('6186', 92.8, 101.48), A('6186', 102.04, 109.36)
r_col, r_aid = A('6186', 109.64, 115.66), A('6186', 130.24, 140.38)
# 122–124 — тихий повтор «снижается себестоимость процедуры» → вырезаем
r_ch1, r_ch2 = A('6186', 115.9, 120.25), A('6186', 125.15, 128.95)
G11A = [P7('ss', r_ss, BLOND), P7('rec', r_rec, BLOND3), P7('shine', r_sh, RESB), P7('col', r_col, APPLY2),
        P7('cheap', r_ch1, APPLY, exact=True), P7('cheap', r_ch2, APPLY, exact=True), P7('aid', r_aid, HOT2), FIN(RES1), END(PH88)]
G11B = [P7('ss', r_ss, BLOND2), P7('rec', r_rec, BLOND), P7('shine', r_sh, RESB), P7('col', r_col, APPLY),
        P7('cheap', r_ch1, APPLY2, exact=True), P7('cheap', r_ch2, APPLY2, exact=True), P7('aid', r_aid, HOT1), FIN(RES2), END(PH87)]
G11C = [P7('ss', r_ss, BLOND3), P7('rec', r_rec, BLOND), P7('shine', r_sh, RESB), FIN(RES1, 3.0), END(PH88)]

# ---------- G12: 6188 отступ 2–3 см + температура ----------
# Катя у клиентки: сверху Катя, снизу крупно голова клиентки и руки Кати из того же кадра
T88 = (1.3, 420, 820, 150)
def D8(tag, a, bz=(1.8, 780, 1000, 480), **k):
    return dict(kind='dual', tag=tag, a=a, tz=T88, bz=bz, **k)
f_f, f_t, f_h = A('6188', 7.22, 14.16), A('6188', 14.46, 25.32), A('6188', 32.98, 38.9)
G12A = [D8('f', f_f), D8('temp', f_t), D8('hat', f_h), FIN(RES1), END(PH88)]
G12B = [D8('f', f_f, (1.6, 780, 1000, 420)), SP('temp', f_t, HOT1, tz=T88), D8('hat', f_h, (1.6, 760, 980, 420)), FIN(RES2), END(PH87)]
G12C = [D8('f', f_f, (2.0, 800, 1020, 560)), SP('temp', f_t, HOT3, tz=T88), D8('hat', f_h, (2.0, 740, 980, 560)), FIN(RES1, 3.0), END(PH88)]

ALL7 = {f'g{n}{v}': globals()[f'G{n}{v.upper()}'] for n in range(10, 13) for v in 'abc'}
MUS7 = {k: ('m2', 'm3', 'm1')[i % 3] for i, k in enumerate(ALL7)}

if __name__ == '__main__':
    if sys.argv[1] == 'edges':
        edge_check([ALL7[k] for k in sys.argv[2:]])
    else:
        for k in sys.argv[1:]:
            m = build(ALL7[k], k, music=G2 + MUS7[k] + '.wav')
            print('==', k, round(m['dur'], 2)); show(m)
