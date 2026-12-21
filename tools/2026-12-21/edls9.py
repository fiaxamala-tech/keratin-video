# Январь: G13–G15 (6190 запах, 6192 закрутка + 3 ошибки, 6193 толстые пряди / затылок на три).
# Формат «Катя + работа»: сверху Катя рассказывает, снизу действие (крупно из того же кадра, b-roll или её руки из того же видео).
# 6190: миска в руках — ниже кропа верха, в кадр не попадает. Кадры 6189 не используем.
import sys
sys.path.insert(0, '/home/claude/g2')
from edls7 import *

# ---------- G13: 6190 от чего зависит запах ----------
T90 = (1.3, 420, 700, 250)                 # Катя по пояс; миска (y≈1150+) не попадает
def D90(tag, a, bz=(1.6, 450, 1380, 480), **k):
    return dict(kind='dual', tag=tag, a=a, tz=T90, bz=bz, **k)
def S90(tag, a, bot, **k):
    return SP(tag, a, bot, tz=T90, **k)
z_gl, z_aid, z_why = A('6190', 6.0, 9.6), A('6190', 22.44, 26.74), A('6190', 26.74, 31.64)
z_frc, z_por, z_hot, z_sm = A('6190', 31.82, 41.34), A('6190', 41.58, 53.36), A('6190', 53.36, 57.32), A('6190', 57.54, 70.34)
G13A = [D90('gl', z_gl), S90('aid', z_aid, APPLY2), S90('why', z_why, HOT1), S90('force', z_frc, HOT2),
        S90('por', z_por, BLOND3), S90('por', z_hot, HOT3), S90('smooth', z_sm, RESB), FIN(RES1), END(PH88)]
G13B = [D90('gl', z_gl, (1.4, 450, 1380, 400)), S90('aid', z_aid, APPLY), S90('why', z_why, HOT3), S90('force', z_frc, HOT1),
        S90('por', z_por, BLOND), S90('por', z_hot, HOT2), S90('smooth', z_sm, RESB), FIN(RES2), END(PH87)]
G13C = [S90('why', z_why, HOT2), S90('force', z_frc, HOT3), S90('por', z_por, BLOND2), S90('por', z_hot, HOT1),
        S90('smooth', z_sm, RESB), FIN(RES1, 3.0), END(PH88)]

# ---------- G14: 6192 закрутка + 3 ошибки (оператор снимает руки) ----------
# сверху — Катя у клиентки из 6179 (без речи), снизу — руки из этого видео синхронно с голосом
k_how, k_why = A('6192', 6.5, 29.42), A('6192', 30.0, 39.5)
k_e1, k_e2a, k_e2b = A('6192', 42.08, 50.44), A('6192', 56.74, 58.18), A('6192', 61.78, 65.96)   # «Подожди» и первый дубль «Вторая ошибка» вырезаны
k_e3a, k_e3b = A('6192', 67.78, 69.68), A('6192', 71.54, 75.6)
k_e3c = A('6192', 77.18, 82.22)                                                                  # дубль 86–91 не берём
def R9(tag, a, top=KAT, by=480, **k):
    return R(tag, a, top, by, **k)
G14A = [R9('how', k_how), R9('why', k_why, KAT2), R9('e1', k_e1), R9('e2', k_e2a, KAT2, exact=True), R9('e2', k_e2b, KAT2),
        R9('e3', k_e3a, exact=True), R9('e3', k_e3b), R9('e3', k_e3c), FIN(RES1), END(PH88)]
G14B = [R9('how', k_how, KAT2, 420), R9('why', k_why, KAT, 420), R9('e3', k_e3a, KAT2, 420, exact=True), R9('e3', k_e3b, KAT2, 420),
        R9('e3', k_e3c, KAT2, 420), FIN(RES2), END(PH87)]
G14C = [R9('e1', k_e1, KAT2, 560), R9('e2', k_e2a, KAT, 560, exact=True), R9('e2', k_e2b, KAT, 560), R9('e3', k_e3a, KAT2, 560, exact=True),
        R9('e3', k_e3b, KAT2, 560), R9('e3', k_e3c, KAT2, 560), R9('why', k_why, KAT, 560), FIN(RES1, 3.0), END(PH88)]

# ---------- G15: 6193 толстые пряди, затылок на три ----------
T93 = (1.3, 420, 820, 240)
HAND93 = ('6193', 37.5, 9.0, 480, 0, 1.0)     # её руки: делит затылок широкими прядями (то же видео)
HAND93B = ('6193', 44.0, 4.5, 420, 0, 1.0)
def S93(tag, a, bot, **k):
    return SP(tag, a, bot, tz=T93, **k)
p_q1, p_q2 = A('6193', 3.58, 10.9), A('6193', 15.6, 18.9)          # 10,9–15,6 — неразборчиво, вырезано
p_bef, p_now = A('6193', 19.06, 29.74), A('6193', 30.0, 32.72)
p_nape = A('6193', 35.74, 44.1)
p_fast = A('6193', 51.6, 54.66)                                     # второй дубль — Катя в кадре
G15A = [S93('q', p_q1, HAND93), S93('q', p_q2, HAND93), S93('before', p_bef, APPLY), S93('now', p_now, HAND93B),
        R9('nape', p_nape, KAT2), S93('fast', p_fast, HAND93), FIN(RES1), END(PH88)]
G15B = [S93('q', p_q1, HAND93B), S93('q', p_q2, HAND93B), S93('before', p_bef, APPLY2), S93('now', p_now, HAND93),
        R9('nape', p_nape, KAT, 420), S93('fast', p_fast, HAND93B), FIN(RES2), END(PH87)]
G15C = [S93('before', p_bef, APPLY), S93('now', p_now, HAND93B), R9('nape', p_nape, KAT2, 560), S93('fast', p_fast, HAND93),
        FIN(RES1, 3.0), END(PH88)]

ALL9 = {f'g{n}{v}': globals()[f'G{n}{v.upper()}'] for n in range(13, 16) for v in 'abc'}
MUS9 = {k: ('m3', 'm1', 'm2')[i % 3] for i, k in enumerate(ALL9)}

if __name__ == '__main__':
    for k in sys.argv[1:]:
        m = build(ALL9[k], k, music=G2 + MUS9[k] + '.wav')
        print('==', k, round(m['dur'], 2)); show(m)
