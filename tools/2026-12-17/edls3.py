# Группы 3 (IMG_6187 «моя формула на тонкие») и 4 (IMG_6189 «правило 10 % активатора») — 18.12
import sys
sys.path.insert(0, '/home/claude/g2')
from edls2 import *

# --- группа 3: Катя (6187, увеличено) сверху, работа с составами (6189) снизу
TZ = (1.5, 480, 640, 300)
J1 = ('6189', 3.0, 5.0, 620, 0, 1.0)      # баночки, руки
J2 = ('6189', 12.0, 5.0, 620, 0, 1.0)
POUR = ('6189', 55.0, 4.0, 560, 0, 1.0)   # наливает в мисочку
J3 = ('6189', 28.0, 5.0, 600, 0, 1.0)
MIX = ('6189', 74.0, 8.0, 640, 0, 1.0)    # размешивает

f_intro, f_plast = A('6187', 3.85, 7.45), A('6187', 13.45, 20.25)
f_gloss, f_aid = A('6187', 20.3, 22.95), A('6187', 23.0, 27.0)


def S3(tag, a, bot):
    return dict(kind='split', tag=tag, a=a, bot=bot, tz=TZ, hard_end=(tag == 'intro'))


G3A = [S3('intro', f_intro, J1), S3('plast', f_plast, J2), S3('gloss', f_gloss, POUR), S3('aid', f_aid, J3), PH('final', PH88, 4.2), END(PH88)]
G3B = [S3('intro', f_intro, POUR), S3('plast', f_plast, J1), S3('gloss', f_gloss, MIX), S3('aid', f_aid, J2), PH('final', PH87, 3.6, (1.06, 1.0)), END(PH87)]
G3C = [S3('intro', f_intro, MIX), S3('plast', f_plast, J3), S3('gloss', f_gloss, POUR), S3('aid', f_aid, J1), PH('final', PH88, 3.6, (1.12, 1.02)), END(PH88)]

# --- группа 4: Катя у клиентки (6179, немая) сверху, весы/дозировка (6189) снизу — синхронно с голосом
KAT = ('6179', 0.0, 12.0, 380, 80, 1.6)
KAT2 = ('6179', 2.0, 10.0, 400, 120, 1.5)
s1, s3, s4 = A('6189', 14.6, 21.4), A('6189', 40.4, 48.9), A('6189', 49.3, 55.3)
s5, s6, s7, s8 = A('6189', 55.9, 67.2), A('6189', 72.4, 76.5), A('6189', 76.6, 80.1), A('6189', 80.3, 85.9)


def R(tag, a, top=KAT, by=620):
    return dict(kind='splitrev', tag=tag, a=a, topb=top, by=by)


G4A = [R('gold', s8), R('r36', s1), R('r40', s3), R('aid', s4), R('rule', s5), R('mass', s6, by=600), R('sure', s7),
       PH('final', PH87, 4.2), END(PH87)]
G4B = [R('rule', s5, KAT2, 560), R('r36', s1, KAT2, 560), R('r40', s3, KAT2, 560), R('mass', s6, KAT2), R('sure', s7, KAT2), R('gold', s8, KAT2),
       PH('final', PH88, 3.6, (1.0, 1.1)), END(PH88)]
G4C = [R('r36', s1, by=700), R('r40', s3, by=700), R('rule', s5), R('mass', s6), R('sure', s7), R('gold', s8),
       PH('final', PH87, 3.6, (1.1, 1.0)), END(PH87)]

ALL3 = dict(g3a=G3A, g3b=G3B, g3c=G3C, g4a=G4A, g4b=G4B, g4c=G4C)
MUS3 = dict(g3a='m3', g3b='m1', g3c='m2', g4a='m1', g4b='m2', g4c='m3')

if __name__ == '__main__':
    if sys.argv[1] == 'edges':
        edge_check([ALL3[k] for k in ALL3])
    else:
        for k in sys.argv[1:]:
            m = build(ALL3[k], k, music=G2 + MUS3[k] + '.wav')
            print('==', k, round(m['dur'], 2)); show(m)
