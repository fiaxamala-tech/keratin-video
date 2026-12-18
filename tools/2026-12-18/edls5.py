# Группы на 01–03.01 (Катя 18.12): 6243 (+лайфхак 6249), 6249, 6252, 6256 (+концовка 6218), 6258. Формат «Катя + работа».
import sys
sys.path.insert(0, '/home/claude/g2')
from edls2 import *

RES1 = ('6273', 1.0, 4.0, 0, 0, 1.0, 1920)     # результат: блестящие прямые волосы, весь кадр
RES2 = ('6274', 0.3, 4.0, 0, 0, 1.0, 1920)
FIN = lambda r, d=3.4: dict(kind='closeloop', tag='final', a=None, dur=d, bot=r)
KAT = ('6179', 0.6, 6.0, 250, 0, 1.6)      # Катя у клиентки, смотрит в камеру (без речи)
KAT2 = ('6179', 0.8, 6.0, 230, 40, 1.45)
THR['6249'] = -44.
THR.update({'6252': -50., '6256': -50., '6218': -50., '6258': -48.})

def SP(tag, a, bot, **k):
    return dict(kind='split', tag=tag, a=a, bot=bot, **k)

NOSPLIT = {'each', 'why', 'lh'}   # тихие слова внутри фраз 6249 — режем куском целиком

def R(tag, a, top=KAT, by=560, **k):
    if a[0] == '6249' and tag in NOSPLIT:
        k.setdefault('split', False)
    return dict(kind='splitrev', tag=tag, a=a, topb=top, by=by, **k)

# ---------- T: 6243 «две температуры» + лайфхак 6249 ----------
TZ43 = (1.25, 540, 760, 250)
TZ49 = (1.0, 540, 960, 0)
HOT1, HOT2, HOT3, HOT4 = ('6244', 2.0, 6.0, 480, 0, 1.0), ('6244', 30.0, 6.0, 480, 0, 1.0), ('6240', 20.0, 6.0, 420, 0, 1.0), ('6244', 55.0, 6.0, 480, 0, 1.0)
t_q, t_only, t_here = A('6243', 9.1, 15.35), A('6243', 15.3, 23.95), A('6243', 24.2, 29.9)
t_then, t_same, t_pass = A('6243', 30.3, 36.3), A('6243', 36.5, 42.9), A('6243', 49.85, 56.9)
t_hack = A('6249', 0.0, 16.6)
def TT(tag, a, bot, **k):
    return SP(tag, a, bot, tz=TZ43, **k)
GTA = [TT('q', t_q, HOT1, hard=True), TT('only', t_only, BLOND), TT('here', t_here, BLOND2), TT('then', t_then, HOT2), TT('same', t_same, HOT3),
       TT('pass', t_pass, HOT4, hard=True, hard_end=True), SP('hack', t_hack, HOT1, tz=TZ49), FIN(RES1), END(PH88)]
GTB = [TT('q', t_q, HOT2, hard=True), TT('only', t_only, BLOND2), TT('here', t_here, BLOND), TT('then', t_then, HOT3), TT('same', t_same, HOT4),
       TT('pass', t_pass, HOT1, hard=True, hard_end=True), SP('hack', t_hack, HOT2, tz=TZ49), FIN(RES2), END(PH87)]
GTC = [TT('q', t_q, HOT3, hard=True), TT('only', t_only, BLOND), TT('here', t_here, BLOND2), TT('then', t_then, HOT1), TT('same', t_same, HOT2),
       TT('pass', t_pass, HOT4, hard=True, hard_end=True), SP('hack', t_hack, HOT3, tz=TZ49), FIN(RES1, 3.0), END(PH88)]

# ---------- W: 6249 широкие пряди ----------
WSIDE = ('6249', 86.0, 6.0, 520, 0, 1.0)     # расчёска сбоку (кадры самого ролика)
WIRON = ('6249', 100.0, 5.0, 520, 0, 1.0)
w_hook, w_roots, w_comb = A('6249', 67.4, 75.5), A('6249', 78.4, 84.2), A('6249', 84.3, 92.0)
w_narrow, w_each, w_why = A('6249', 97.5, 103.0), A('6249', 106.9, 116.0), A('6249', 115.95, 122.15)
w_ends, w_lh = A('6249', 122.2, 124.8), A('6249', 126.8, 130.0)
GWA = [SP('hook', w_hook, WSIDE, tz=(1.25, 540, 760, 200)), R('roots', w_roots), R('comb', w_comb), R('narrow', w_narrow), R('each', w_each),
       R('why', w_why), R('ends', w_ends), R('lh', w_lh, hard=True), FIN(RES1), END(PH88)]
GWB = [SP('hook', w_hook, WIRON, tz=(1.25, 540, 760, 200)), R('roots', w_roots, KAT2, 600), R('comb', w_comb, KAT2, 600), R('narrow', w_narrow, KAT2, 600),
       R('each', w_each, KAT2, 600), R('why', w_why, KAT2, 600), R('ends', w_ends, KAT2, 600), R('lh', w_lh, KAT2, 600, hard=True), FIN(RES2), END(PH87)]
GWC = [SP('hook', w_hook, WSIDE, tz=(1.25, 540, 760, 200)), R('roots', w_roots, by=500), R('comb', w_comb, KAT2, 500), R('narrow', w_narrow, by=500),
       R('each', w_each, KAT2, 500), R('why', w_why, by=500), R('ends', w_ends, KAT2, 500), R('lh', w_lh, by=500, hard=True), FIN(RES1, 3.0), END(PH88)]

# ---------- F: 6252 пряди у лица ----------
FACE1, FACE2, FACE3 = ('6254', 2.0, 6.0, 480, 0, 1.0), ('6255', 8.0, 6.0, 480, 0, 1.0), ('6254', 20.0, 6.0, 480, 0, 1.0)
f_hook, f_angle, f_life = A('6252', 3.3, 9.98), A('6252', 14.2, 22.2), A('6252', 30.55, 35.8)
TF = (1.0, 540, 960, 330)
GFA = [SP('hook', f_hook, FACE1, tz=TF, exact=True), R('angle', f_angle, by=480), SP('life', f_life, FACE2, tz=TF, exact=True), FIN(RES1), END(PH88)]
GFB = [SP('hook', f_hook, FACE2, tz=TF, exact=True), R('angle', f_angle, KAT2, 520), SP('life', f_life, FACE3, tz=TF, exact=True), FIN(RES2), END(PH87)]
GFC = [SP('hook', f_hook, FACE3, tz=TF, exact=True), R('angle', f_angle, by=440), SP('life', f_life, FACE1, tz=TF, exact=True), FIN(RES2, 3.0), END(PH88)]

# ---------- V: 6256 виски + концовка 6218 ----------
TEMP1, TEMP2, TEMP3 = ('6256', 40.0, 6.0, 480, 0, 1.0), ('6256', 50.0, 6.0, 480, 0, 1.0), ('6254', 26.0, 5.0, 480, 0, 1.0)
v_main, v_end = A('6256', 7.15, 20.45), A('6218', 6.45, 19.8)
GVA = [SP('main', v_main, TEMP1, tz=TF, exact=True), SP('why', v_end, TEMP2, tz=TF, exact=True), FIN(RES1), END(PH88)]
GVB = [SP('main', v_main, TEMP2, tz=TF, exact=True), SP('why', v_end, HOT1, tz=TF, exact=True), FIN(RES2), END(PH87)]
GVC = [SP('main', v_main, TEMP3, tz=TF, exact=True), SP('why', v_end, TEMP1, tz=TF, exact=True), FIN(RES1, 3.0), END(PH88)]

# ---------- S: 6258 шампунь после кератина ----------
BOTTLE, PALMS = ('6266', 0.5, 5.0, 300, 0, 1.0), ('6266', 8.5, 5.0, 300, 0, 1.0)
WASH1, WASH2, CLEAR, SMILE = ('6264', 6.0, 8.0, 500, 0, 1.0), ('6266', 17.0, 8.0, 400, 0, 1.0), ('6265', 0.5, 4.0, 400, 0, 1.0), ('6264', 0.5, 4.0, 200, 0, 1.0)
s_hook, s_must, s_before = A('6258', 5.7, 11.6), A('6258', 12.0, 24.1), A('6258', 24.3, 35.9)
s_jk, s_mech, s_mech2 = A('6258', 41.7, 45.7), A('6258', 54.3, 60.0), A('6258', 73.0, 79.3)
s_how, s_drops = A('6258', 90.3, 98.3), A('6258', 98.6, 114.5)
GSA = [SP('hook', s_hook, WASH1, tz=TF), SP('must', s_must, BOTTLE, tz=TF), SP('before', s_before, SMILE, tz=TF), SP('jk', s_jk, BOTTLE, tz=TF),
       SP('mech', s_mech, WASH2, tz=TF), SP('mech', s_mech2, WASH2, tz=TF), SP('how', s_how, WASH1, tz=TF), SP('drops', s_drops, PALMS, tz=TF), FIN(RES1), END(PH88)]
GSB = [SP('hook', s_hook, BOTTLE, tz=TF), SP('must', s_must, PALMS, tz=TF), SP('before', s_before, WASH1, tz=TF), SP('jk', s_jk, SMILE, tz=TF),
       SP('mech', s_mech, WASH2, tz=TF), SP('mech', s_mech2, WASH2, tz=TF), SP('how', s_how, CLEAR, tz=TF), SP('drops', s_drops, PALMS, tz=TF), FIN(RES2), END(PH87)]
GSC = [SP('hook', s_hook, WASH2, tz=TF), SP('must', s_must, BOTTLE, tz=TF),
       SP('mech', s_mech, WASH1, tz=TF), SP('mech', s_mech2, WASH1, tz=TF), SP('how', s_how, CLEAR, tz=TF), SP('drops', s_drops, PALMS, tz=TF), FIN(RES1, 3.0), END(PH88)]

ALL5 = dict(tta=GTA, ttb=GTB, ttc=GTC, wwa=GWA, wwb=GWB, wwc=GWC, ffa=GFA, ffb=GFB, ffc=GFC, vva=GVA, vvb=GVB, vvc=GVC, ssa=GSA, ssb=GSB, ssc=GSC)
MUS5 = {k: ('m1', 'm2', 'm3')[i % 3] for i, k in enumerate(ALL5)}

if __name__ == '__main__':
    if sys.argv[1] == 'edges':
        edge_check([ALL5[k] for k in sys.argv[2:]])
    else:
        for k in sys.argv[1:]:
            m = build(ALL5[k], k, music=G2 + MUS5[k] + '.wav')
            print('==', k, round(m['dur'], 2)); show(m)
