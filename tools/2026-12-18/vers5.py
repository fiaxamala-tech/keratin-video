# Оформление групп на 01–03.01 (6243+6249, 6249, 6252, 6256+6218, 6258). Хуки — «Хуки — правила v3» + итоги G1/G2.
import sys
sys.path.insert(0, '/home/claude/g2')
from vers3 import *   # cover, intro, mini_intro, band2, consult, cheat, endcard ...

L = lambda *rows: tuple(tuple(r) for r in rows)
w_, i_ = 'white', 'ink'

SPEC = {
    'tt': dict(
        cov={'a': L([('Одна температура —', w_)], [('не всегда', i_)]),
             'b': L([('Отросшее', w_)], [('осветление?', w_)], [('Меняй температуру', i_)]),
             'c': L([('Когда я беру', w_)], [('две температуры', w_)], [('утюга', i_)])},
        bands=[('only', 'ТОЛЬКО ЕСЛИ ВОЛОСЫ ОТРОСЛИ', 'после осветления, нанопластики или химзавивки'),
               ('here', 'РАЗНЫЕ ПО КАЧЕСТВУ', 'здесь натуральные · здесь осветлённые'),
               ('then', 'ПОДБИРАЮ ТЕМПЕРАТУРУ', 'под разный тип повреждений'),
               ('same', 'ВОЛОСЫ ОДИНАКОВЫЕ?', 'тогда температура одна'),
               ('pass', 'ДОСТАТОЧНО ПРОВОДОК', 'чтобы волос зафиксировался'),
               ('hack', 'ЛАЙФХАК', 'нельзя горячее — добирай эффект проводками')],
        jk='same', ad='first180', consult='c',
        cheat=('ДВЕ ТЕМПЕРАТУРЫ', 'длина и концы · Катя Стриж',
               (('1', 'Отросло осветление?', 'на длину и концы — разная температура'), ('2', 'Волосы одинаковые', 'температура одна'),
                ('3', 'Нельзя горячее?', 'добирай эффект количеством проводок')))),
    'ww': dict(
        cov={'a': L([('Широкая прядь —', w_)], [('не проблема', i_)]),
             'b': L([('Прядь не влезает', w_)], [('в утюжок?', w_)], [('Веди расчёску сбоку', i_)]),
             'c': L([('Объединяю', w_)], [('серединку —', w_)], [('и быстрее', i_)])},
        bands=[('roots', 'КОРНИ — ОТДЕЛЬНО', 'а серединку смело объединяем'), ('comb', 'РАСЧЁСКА СБОКУ', 'прядку собираем к центру'),
               ('narrow', 'УЗКАЯ ПРЯДКА', 'прекрасно умещается в утюжок'), ('each', 'КАЖДЫЙ ПЕРЕХВАТ — СБОКУ', 'снова чуть-чуть сбоку'),
               ('why', 'СНИЗУ НЕ ВЛЕЗЕТ', 'поэтому расчёска сбоку'), ('ends', 'И КОНЦЫ ТАК ЖЕ', 'удобный лайфхак для мастеров')],
        jk='each', ad='students', consult='c',
        cheat=('ШИРОКИЕ ПРЯДИ', 'быстрее без потери качества · Катя Стриж',
               (('1', 'Корни — отдельно', 'серединку смело объединяем'), ('2', 'Расчёска сбоку', 'прядку собираем к центру'),
                ('3', 'Узкая прядка', 'прекрасно умещается в утюжок')))),
    'ff': dict(
        cov={'a': L([('Разная длина у лица —', w_)], [('меняй угол', i_)]),
             'b': L([('Пряди у лица', w_)], [('выпадают?', w_)], [('Оттяни в сторону', i_)]),
             'c': L([('Лайфхак', w_)], [('для прядей у лица', i_)])},
        bands=[('angle', 'МЕНЯЕМ УГОЛ', 'оттянули в сторону — и они одной длины'), ('life', 'ЛАЙФХАК СКОРОСТИ', 'ускоряет кератин')],
        jk='life', ad='leader', consult=None,
        cheat=('ПРЯДИ У ЛИЦА', 'разной длины · Катя Стриж',
               (('1', 'Пряди разной длины', 'у лица — обычное дело'), ('2', 'Меняем угол', 'оттягиваем в сторону'),
                ('3', 'Одна длина', 'и работаем быстрее')))),
    'vv': dict(
        cov={'a': L([('Виски: концы —', w_)], [('всей зоной сразу', i_)]),
             'b': L([('Виски идут долго?', w_)], [('Объедини концы', i_)]),
             'c': L([('Так я', w_)], [('дорабатываю виски', i_)])},
        bands=[('main', 'ВИСОЧНАЯ ЗОНА', 'каждая прядка 3–4 раза → концы всей зоной'),
               ('why', 'БЫСТРЕЕ — ЗНАЧИТ', 'больше клиентов, денег и времени с ребёнком')],
        jk='why', ad='since_ke', consult=None,
        cheat=('ВИСКИ', 'быстро и качественно · Катя Стриж',
               (('1', 'Каждая прядка', 'по концам 3–4 раза'), ('2', 'Потом все вместе', 'концы всей височной зоны целиком'),
                ('3', 'Быстрее', 'больше клиентов и времени для себя')))),
    'ss': dict(
        cov={'a': L([('Ошибка при первом', w_)], [('мытье после кератина', i_)]),
             'b': L([('Чем мыть после', w_)], [('кератина?', w_)], [('Не любым', i_)]),
             'c': L([('Две капли шампуня —', w_)], [('и эффект дольше', i_)])},
        bands=[('must', 'MUST HAVE · pH 4.0', 'закрывает кутикулу, поддерживает эффект'),
               ('before', 'РАНЬШЕ — 2 ДНЯ НЕ МЫТЬ', 'даже не закалывать и не заправлять за уши'),
               ('jk', 'С JKERATIN — МОЕМ ШАМПУНЕМ', 'сразу после процедуры'),
               ('mech', 'ДВОЕ СУТОК НЕ ТРОГАТЬ', 'состав работает в волосе'),
               ('how', 'НЕ ПРОМЫВАТЬ КАК СЛЕДУЕТ', 'а мягко смыть жирную плёночку'),
               ('drops', '2 КАПЕЛЬКИ ШАМПУНЯ', 'между ладошками — и по всей длине')],
        jk='must', ad='leader', consult='c',
        cheat=('ПЕРВОЕ МЫТЬЁ', 'после кератина · Катя Стриж',
               (('1', 'Must Have pH 4.0', 'закрывает кутикулу и держит эффект'), ('2', 'Двое суток', 'дать составу поработать, не трогать'),
                ('3', '2 капли шампуня', 'мягко смыть жирную плёночку')))),
}
OPT = {'a': dict(speed=1.0, grade='fresh'), 'b': dict(speed=1.03, grade='warm'), 'c': dict(speed=1.02, grade='cool')}
OPT2 = {'a': dict(speed=1.02, grade='neutral'), 'b': dict(speed=1.0, grade='fresh'), 'c': dict(speed=1.04, grade='warm')}


def gen(ver):
    key, v = ver[:2], ver[-1]
    sp = SPEC[key]
    m = Meta2(ver)
    tags = [c['tag'] for c in m.clips]
    first = m.clips[0]['tag']
    f0, e0 = m.T('final')[0], m.T('endcard')[0]
    cov_end = min(max(3.0, m.T(first)[1] - .1), 4.5)
    cov = cover(sp['cov'][v])
    style = 'cream' if v == 'b' else 'ink'
    bl = [(t, band2(str(i + 1) if v != 'b' else None, a, b, style)) for i, (t, a, b) in enumerate([x for x in sp['bands'] if x[0] in tags])]
    jk = brand('jk', 'cream')

    # очередь плашек в зоне «на платье» (не на лице, не на руках, не друг на друге)
    want = []
    if v != 'b':
        want.append((cov_end + .1, 2.8, intro()))
    if sp['jk'] in tags:
        want.append((m.T(sp['jk'])[0] + .2, 3.4, jk))
    if v == 'a':
        want.append((None, 3.0, brand('share', 'cream')))
        want.append((f0 - 3.4, 3.0, brand('sub_katya', 'ink')))
    elif v == 'b':
        want.append((None, 3.0, brand('sub_ke', 'ink')))
    else:
        want.append((None, 3.0, brand(sp['ad'], 'cream')))
    items, last = [], 0.
    for t0, d, spr in want:
        t0 = last + .25 if t0 is None else max(t0, last + .25)
        t1 = min(t0 + d, f0 - .2)
        if t1 - t0 > 1.2:
            items.append((t0, t1, spr)); last = t1
    cheatd = cheat(*sp['cheat']) if v == 'a' else None
    fin_name = dark_bar([('Катя Стриж', 'white')], 84, padx=44)
    lab = dark_bar([('Все составы Jkeratin — у нас', 'white')], 40, padx=30)

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        if t < f0:
            divider(fr)
        cover_show(fr, cov, t, cov_end)
        if v == 'b':
            slide_in(fr, mini_intro(), W - 470 - 30, 40, t, cov_end + .1, cov_end + 4.2, frm='pop')
        for tg, spr in bl:
            a, b = m.T(tg)
            a = max(a, cov_end + .3)
            if b - a > .6:
                band2_show(fr, spr, t, a, b - .03)
        seq(fr, t, items)
        if f0 <= t < e0:
            if cheatd:
                cheat_show(fr, t, f0, cheatd[0], cheatd[1], top=230)
                slide_in(fr, jk, (W - jk.shape[1]) / 2, 1400, t, f0 + .9, e0 + .2, frm='up')
            else:
                p = eo3(prog(t, f0 + .1, .45))
                blit(fr, fin_name, W / 2 - fin_name.shape[1] / 2, 480 + 40 * (1 - p), p)
                blit(fr, lab, W / 2 - lab.shape[1] / 2, 650 + 40 * (1 - p), p)
                slide_in(fr, jk, (W - jk.shape[1]) / 2, 780, t, f0 + .3, e0 + .2, frm='up')
                if sp['consult'] == v:
                    slide_in(fr, consult(), 60, 950, t, f0 + .6, e0 + .2, frm='up')
                else:
                    slide_in(fr, order_pill(), (W - 430) / 2, 950, t, f0 + .6, e0 + .2, frm='pop')
                    c_ = brand('course', 'cream')
                    slide_in(fr, c_, (W - c_.shape[1]) / 2, 1070, t, f0 + .9, e0 + .2, frm='up')
        return endcard_show(fr, t, e0)

    ev = [(cov_end + .1, 'pop')] + [(max(m.T(tg)[0], cov_end + .3), 'whoosh') for tg, _ in bl] + \
         [(f0, 'whoosh'), (f0 + .7, 'ding'), (e0, 'swish')]
    opt = (OPT if key in ('tt', 'ff', 'ss') else OPT2)[v]
    return m, fn, ev, opt


KEYS5 = [g + v for g in ('tt', 'ww', 'ff', 'vv', 'ss') for v in 'abc']

if __name__ == '__main__':
    mode = sys.argv[1]
    for k in sys.argv[2:]:
        m, fn, ev, opt = gen(k)
        if mode == 'sheet':
            ts = [0.0, 2.0, 3.6] + list(np.arange(5.0, m.dur, max(1.2, m.dur / 20))) + [m.dur - 1.0]
            sheet2(k, fn, ts, G2 + f'sheet5_{k}.jpg', scale=.2, per=8)
            print('sheet', k, len(ts), flush=True)
        else:
            n = run2(k, fn, ev, G2 + f'out/{k}.mp4', **opt)
            print('render', k, n, flush=True)
