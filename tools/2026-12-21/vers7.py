# Оформление по договорённым форматам (Катя 19.12: «как договаривались в этой беседе»):
#   A — «Шпаргалка»: шкала шагов сверху + ленты с номерами на стыке + подсказки + шпаргалка в финале
#   B — «Переписка»: вопрос ученицы → «печатает…» → ответы Кати пузырями (+ Jkeratin пузырём)
#   C — «Миф / Правда» (или «Ошибка / Правильно»): зачёркнутый миф → правда, стеклянные карточки по пунктам
# Обязательно во всех: хук-обложка с 0 с ≥3 с, «Катя Стриж — технолог…», Jkeratin в кадре, зелёная концовка 1,5 с.
import sys
sys.path.insert(0, '/home/claude/g2')
import vers5, vers6   # noqa: F401 (vers6 дописывает SPEC групп g5–g9)
from vers5 import *

SPEC = vers5.SPEC
Q = 'Вопрос ученицы'
K = 'Катя Стриж'
# chat: (тег или '_start', сдвиг, текст, сторона, кто); myth: (вид, миф, правда)
EXTRA = {
    'g5': dict(chat=[('_start', 0, 'Как отступать от корней, если клиентка хочет объём?', 'l', Q),
                     ('hat', .3, 'На шляпной зоне нащупываю бугорки на коже головы и отступаю от них', 'r', K),
                     ('usual', .2, 'В остальных зонах — как обычно, сантиметр-полтора', 'r', K),
                     ('fuzz', .2, 'А пушок по краю?', 'l', Q),
                     ('fuzz', 4.0, 'Прорабатываю отдельно: наношу состав и прохожу утюжком', 'r', K),
                     ('imp', .2, 'Кому-то это важно, кому не важно — не делаем', 'r', K)],
               myth=('myth', 'Для объёма отступ везде одинаковый', 'Отступ на шляпной зоне — от бугорков на коже головы')),
    'g6': dict(chat=[('_start', 0, 'Клиентка с осветлением — что вы меняете?', 'l', Q),
                     ('ans', .1, 'Сначала спрашиваю: было осветление, химзавивка или нанопластика?', 'r', K),
                     ('why', 2.0, 'Если было — другая температура утюжка, активатор S+S и реконструкция', 'r', K),
                     ('not', .1, 'Не было — это не требуется', 'r', K)],
               myth=('myth', 'На осветлённых — всё как на натуральных', 'Было осветление — другая температура, S+S и реконструкция')),
    'g7': dict(chat=[('_start', 0, 'Какой состав брать на тонкие волосы?', 'l', Q),
                     ('a', 6.0, 'Спрашиваю клиентку: важнее сильный эффект или комфорт?', 'r', K),
                     ('c', .1, 'Комфорт, но чтобы подольше держалось', 'l', 'Клиентка'),
                     ('d', .5, 'Тогда Пластика от Jkeratin — выпрямит и будет комфортно', 'r', K)],
               myth=('myth', 'Сильный состав — всегда лучше', 'Важен комфорт — Пластика, сильный эффект — Shine или Afro')),
    'g8': dict(chat=[('_start', 0, 'Чем работать на тонких, если запах мешает?', 'l', Q),
                     ('shine', .3, 'Shine — самый сильный, но во время процедуры сильный запах', 'r', K),
                     ('plast', .3, 'Самая комфортная — Пластика', 'r', K),
                     ('plast', 8.0, 'На блонде нейтрализует желтизну и восстанавливает изнутри', 'r', K),
                     ('rich', .3, 'Очень богатый питательный состав — за это я её и люблю', 'r', K),
                     ('long', .2, 'До 5 месяцев при правильном применении', 'r', K)],
               myth=('myth', 'Комфортный состав — значит слабый эффект', 'Пластика — комфорт и эффект до 5 месяцев на тонких')),
    'g9': dict(chat=[('_start', 0, 'Без активатора кератин не получится?', 'l', Q),
                     ('b', .2, 'Получится! Главное — питательный состав', 'r', K),
                     ('c', .3, 'Активаторы не повышают себестоимость, а клиенты любят особенное', 'r', K),
                     ('c', 8.0, 'Расскажите им про активаторы — и станете любимым мастером', 'r', K)],
               myth=('myth', 'Без активатора кератин не получится', 'Можно без активатора — главное питательный состав')),
    'tt': dict(chat=[('_start', 0, 'Когда брать разную температуру на длину и концы?', 'l', Q),
                     ('only', .3, 'Только если волосы отросли после осветления, нанопластики или химзавивки', 'r', K),
                     ('same', .2, 'Волосы одинаковые — температура одна', 'r', K),
                     ('hack', .3, 'А если нельзя горячее — добирай эффект проводками', 'r', K)],
               myth=('myth', 'На концы всегда нужна другая температура', 'Две температуры — только если волосы разные по качеству')),
    'ww': dict(chat=[('_start', 0, 'Широкая прядь не влезает в утюжок — что делать?', 'l', Q),
                     ('roots', .2, 'Корни — отдельно, а серединку смело объединяем', 'r', K),
                     ('comb', .2, 'Расчёску подносим чуть сбоку, собрав прядку к центру', 'r', K),
                     ('why', .2, 'Снизу прядка в утюжок не уместится', 'r', K),
                     ('lh', .1, 'Очень удобный лайфхак для мастеров', 'r', K)],
               myth=('bad', 'Подносить расчёску к широкой пряди снизу', 'Расчёска сбоку — прядка собирается к центру')),
    'ff': dict(chat=[('_start', 0, 'Пряди у лица разной длины — как работать быстро?', 'l', Q),
                     ('angle', .2, 'Просто меняем угол: оттягиваем в сторону', 'r', K),
                     ('life', .2, 'И они одной длины — так кератин быстрее', 'r', K)],
               myth=('myth', 'Разную длину у лица не выровнять', 'Оттяни пряди в сторону — и они одной длины')),
    'vv': dict(chat=[('_start', 0, 'Виски идут долго — как ускорить?', 'l', Q),
                     ('main', 2.0, 'По концам каждой прядки 3–4 раза, потом концы всей зоной вместе', 'r', K),
                     ('why', .3, 'Быстрее — больше клиентов, денег и времени с ребёнком', 'r', K)],
               myth=('myth', 'Скорость в кератине не важна', 'Быстрее — больше клиентов, денег и времени с ребёнком')),
    'ss': dict(chat=[('_start', 0, 'Чем мыть волосы после кератина?', 'l', Q),
                     ('must', .3, 'Шампунем Must Have от Jkeratin с pH 4.0 — он закрывает кутикулу', 'r', K),
                     ('before', .3, 'Раньше двое суток вообще нельзя было мыть', 'r', K),
                     ('jk', .1, 'С Jkeratin моем шампунем сразу', 'r', K),
                     ('mech', .3, 'Но двое суток составу важно поработать в волосе', 'r', K),
                     ('drops', .3, 'Две капельки — и мягко смыть жирную плёночку', 'r', K)],
               myth=('myth', 'После кератина надо как следует промыть волосы', 'Мягко смыть жирную плёнку — двумя каплями Must Have')),
}


def queue(want, f0, start=0.):
    items, last = [], start
    for w in want:
        t0, d, spr = w[:3]
        tmax = w[3] if len(w) > 3 else 1e9
        t0 = last + .25 if t0 is None else max(t0, last + .25)
        if t0 > tmax:          # карточка опоздала к своему фрагменту — не показываем
            continue
        t1 = min(t0 + d, f0 - .2)
        if t1 - t0 > 1.2:
            items.append((t0, t1, spr)); last = t1
    return items, last


BRANDS = ['Extra Gloss', 'Keratin Aid', 'Shine', 'Afro', 'Fix', 'Hair Repair', 'S+S', 'Jkeratin', 'Must Have', 'Keratin.Expert']
def nice(a):
    if not a.isupper():
        return a
    r = a.capitalize()
    for b in BRANDS:
        r = __import__('re').sub(__import__('re').escape(b), b, r, flags=__import__('re').I)
    return r


def gen7(ver):
    key, v = ver[:-1], ver[-1]
    sp, ex = SPEC[key], EXTRA[key]
    m = Meta2(ver)
    tags = [c['tag'] for c in m.clips]
    first = m.clips[0]['tag']
    f0, e0 = m.T('final')[0], m.T('endcard')[0]
    cov_end = min(max(3.0, m.T(first)[1] - .1), 4.5)
    cov = cover(sp['cov'][v])
    bands = [x for x in sp['bands'] if x[0] in tags and m.T(x[0])[1] - max(m.T(x[0])[0], cov_end + .3) > .6]
    bands.sort(key=lambda x: m.T(x[0])[0])          # порядок — как в ролике
    jk = brand('jk', 'cream')
    steps, chs, bl, items, vd = None, None, [], [], None

    if v == 'a':      # ---- Шпаргалка ----
        bl = [(t, band2(str(i + 1), a, b, 'ink')) for i, (t, a, b) in enumerate(bands)]
        steps = [(str(i + 1), max(m.T(t)[0], cov_end + .3), m.T(t)[1]) for i, (t, _, _) in enumerate(bands)]
        want = [(cov_end + .1, 2.8, intro())]
        if sp['jk'] in tags:
            want.append((m.T(sp['jk'])[0] + .2, 3.4, jk))
        want += [(None, 3.0, brand('share', 'cream')), (f0 - 3.4, 3.0, brand('sub_katya', 'ink'))]
        items, _ = queue(want, f0)
    elif v == 'b':    # ---- Переписка ----
        items, _ = queue([(cov_end + .1, 2.6, intro())], f0)
        chs = []
        for tg, off, txt, side, who in ex['chat']:
            if tg == '_start':
                t0 = cov_end + 3.0
            elif tg in tags:
                a, b = m.T(tg); t0 = min(a + off, b - .5)
            else:
                continue
            chs.append([max(t0, (chs[-1][0] + 1.8) if chs else 0), txt, side, who])
        if sp['jk'] in tags:   # Jkeratin — сообщением в переписке
            a, b = m.T(sp['jk'])
            chs.append([max(min(b - 1.0, a + 3.5), chs[-1][0] + 1.8), 'Любимый бренд Jkeratin — заказывайте у нас по выгодным ценам 💚'.replace(' 💚', ''), 'l', 'Keratin.Expert'])
        chs.sort(key=lambda x: x[0])
        chs = [tuple(c) for c in chs if c[0] < f0 - 1.0]
    else:             # ---- Миф / Правда ----
        kind = ex['myth'][0]
        my, segs = verdict('myth' if kind == 'myth' else 'bad', ex['myth'][1], size=46)
        tr, _ = verdict('truth' if kind == 'myth' else 'good', ex['myth'][2], size=46)
        m0 = cov_end + .1
        vd = (my, segs, m0, m0 + 3.4)
        want = [(m0 + 3.5, 3.6, tr), (None, 2.8, intro())]
        for i, (t, a, b) in enumerate(bands):
            ta, tb = m.T(t)
            want.append((ta + .1, min(max(2.2, tb - ta - .3), 4.5), ('card', a, b), tb - 1.6))
            if t == sp['jk']:
                want.append((None, 3.2, jk))
        if sp['jk'] not in [b_[0] for b_ in bands]:
            want.append((None, 3.2, jk))
        want.append((None, 3.0, brand(sp['ad'], 'cream')))
        items, _ = queue(want, f0)
        n_ = 0; it2 = []
        for t0_, t1_, spr in items:          # карточки нумеруем по порядку показа
            if isinstance(spr, tuple) and spr and spr[0] == 'card':
                n_ += 1
                mm_ = __import__('re').match(r'ОШИБКА (\d)$', spr[1])
                spr = qcard(mm_.group(1) if mm_ else str(n_), nice(spr[1]), spr[2])
            it2.append((t0_, t1_, spr))
        items = it2

    cheatd = cheat(*sp['cheat']) if v == 'a' else None
    fin_name = dark_bar([('Катя Стриж', 'white')], 84, padx=44)
    lab = dark_bar([('Все составы Jkeratin — у нас', 'white')], 40, padx=30)

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        if t < f0:
            divider(fr)
        cover_show(fr, cov, t, cov_end)
        for tg, spr in bl:
            a, b = m.T(tg)
            a = max(a, cov_end + .3)
            if b - a > .6:
                band2_show(fr, spr, t, a, b - .03)
        if steps:
            al = clamp(prog(t, steps[0][1] - .1, .35)) * (1 - clamp(prog(t, f0 - .3, .3)))
            progress(fr, t, steps, al, y=40, label='ШАГ', lab_y=62)
        if vd:
            my, segs, a, b = vd
            if a <= t < b + .4:
                slide_in(fr, my, 60, DZ, t, a, b, frm='left')
                strike(fr, 60, DZ, segs, eo3(prog(t, a + 1.2, .7)))
        seq(fr, t, items)
        if chs:
            chat(fr, t, chs, bottom=ex.get('cb', DZ + 290), until=f0 - .2, typing_d=.4)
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
                    c_ = brand('course', 'cream') if v == 'c' else brand('sub_ke', 'ink')
                    slide_in(fr, c_, (W - c_.shape[1]) / 2, 1070, t, f0 + .9, e0 + .2, frm='up')
        return endcard_show(fr, t, e0)

    ev = [(cov_end + .1, 'pop'), (f0, 'whoosh'), (f0 + .7, 'ding'), (e0, 'swish')]
    ev += [(max(m.T(tg)[0], cov_end + .3), 'whoosh') for tg, _ in bl]
    if chs:
        ev += [(c[0], 'blip') for c in chs]
    if vd:
        ev += [(vd[2] + 1.2, 'whoosh'), (vd[3] + .1, 'ding')]
    ev += [(it[0], 'pop') for it in items[1:]] if v == 'c' else []
    opt = (vers5.OPT if key in ('tt', 'ff', 'ss', 'g5', 'g7', 'g9') else vers5.OPT2)[v]
    return m, fn, ev, opt


KEYS7 = [f'g{n}{v}' for n in range(5, 10) for v in 'abc'] + [g + v for g in ('tt', 'ww', 'ff', 'vv', 'ss') for v in 'abc']

if __name__ == '__main__':
    mode = sys.argv[1]
    for k in sys.argv[2:]:
        m, fn, ev, opt = gen7(k)
        if mode == 'sheet':
            ts = [0.0, 2.0, 3.6] + list(np.arange(5.0, m.dur, max(1.2, m.dur / 20))) + [m.dur - 1.0]
            sheet2(k, fn, ts, G2 + f'sheet7_{k}.jpg', scale=.2, per=8)
            print('sheet', k, len(ts), flush=True)
        else:
            n = run2(k, fn, ev, G2 + f'out7/{k}.mp4', **opt)
            print('render', k, n, flush=True)
