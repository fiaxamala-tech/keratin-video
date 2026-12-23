# Оформление v11 (правила Кати 21.12):
#  • с 0-й секунды: хук-карточка (обложка, ≥3 с) + Катя уже говорит суть + в кадре действие;
#  • обязательные плашки — В ПРОЦЕССЕ ролика: «технолог 13 лет» сразу после хука, «подпишись» в первой половине,
#    «Любимый бренд Jkeratin» в середине, реклама/консультация ближе к концу; в конце — только Keratin.Expert;
#  • A — шкала шагов + ленты + шпаргалка; B — переписка (плашки — сообщениями Keratin.Expert); C — миф/правда + карточки.
import sys, re, os, functools
sys.path.insert(0, '/home/claude/g2')
import vers5, vers7
from vers7 import *

L = vers5.L
w_, i_ = 'white', 'ink'
Q, K, KE = 'Вопрос ученицы', 'Катя Стриж', 'Keratin.Expert'


@functools.lru_cache(None)
def endcard2():
    c = Canvas(W, H)
    c.cairo(lambda x: (cgrad(x, 0, 0, W, H, ang=35), x.rectangle(0, 0, W, H), x.fill()))
    def line(txt, y, size, col='white', wgt='Black'):
        c.text(txt, (W - twidth(txt, size, wgt)) / 2, y, size, wgt, color=C[col])
    line('Keratin.', 500, 150)
    line('Expert', 660, 150)
    ww = 560
    c.cairo(lambda x: (rr(x, (W - ww) / 2, 860, ww, 92, 46), rgb(x, 'ink', .92), x.fill()))
    line('since 2013', 874, 54, 'aqual', 'ExtraBold')
    line('Заказывайте Jkeratin у нас', 1010, 54, 'white', 'Black')
    line('Официальный партнёр бренда Jkeratin', 1110, 42, 'white', 'ExtraBold')
    line('Доставка по всей России', 1190, 42, 'ink', 'ExtraBold')
    return c.a


def endcard2_show(fr, t, e0):
    if t < e0:
        return fr
    p = eo3(prog(t, e0, .18))
    blit(fr, endcard2(), W / 2, H / 2, p, 1.04 - .04 * p, anchor=(.5, .5))
    return fr


# ---------------- содержание групп ----------------
SP = {
    'g5': dict(
        cov={'a': L([('Объём у корней?', w_)], [('Отступай от бугорков', i_)]),
             'b': L([('Сохранить объём?', w_)], [('Нащупай бугорки', i_)]),
             'c': L([('Пушок по краю —', w_)], [('не пропускай', i_)])},
        bands=[('bump', 'ОТ БУГОРКОВ', 'нащупываем на коже головы и отступаем'), ('usual', 'ОСТАЛЬНЫЕ ЗОНЫ', 'как обычно — 1–1,5 см'),
               ('fz', 'ПУШОК ПО КРАЮ', 'спереди и сзади — составом и утюжком'), ('imp', 'ПО ЖЕЛАНИЮ', 'кому-то важно, кому-то нет')],
        cheat=('ОБЪЁМ У КОРНЕЙ', 'Катя Стриж',
               (('1', 'Шляпная зона', 'отступ от бугорков'), ('2', 'Остальные зоны', '1–1,5 см'),
                ('3', 'Пушок по краю', 'отдельно: состав + утюжок'))),
        chat=[('_q', 0, 'Как сохранить объём у корней?', 'l', Q),
              ('hat', .2, 'Отступаем именно на шляпной зоне', 'r', K),
              ('bump', .3, 'Нащупываем бугорки на коже головы — и от них начинаем отступать', 'r', K),
              ('usual', .2, 'А здесь — как обычно, сантиметр-полтора', 'r', K),
              ('fz', .4, 'Пушковые волосы по краю спереди и сзади прорабатываем отдельно', 'r', K),
              ('fz', 8.2, 'Наносим на них состав и прорабатываем утюжком', 'r', K)],
        myth=('myth', 'Отступили от корней — пушок по краю не трогаем', 'Пушок по краю прорабатываем отдельно: состав + утюжок'),
        ad={'a': 'course', 'b': 'consult', 'c': 'first180'}),
    'g6': dict(
        cov={'a': L([('Осветлённые волосы?', w_)], [('Меняй 3 вещи', i_)]),
             'b': L([('Блонд на кератин?', w_)], [('Сначала спроси это', i_)]),
             'c': L([('Блонд + кератин =', w_)], [('S+S и реконструкция', i_)])},
        bands=[('ss', 'АКТИВАТОР S+S', 'и процедура реконструкции'), ('if', 'ТЕМПЕРАТУРА УТЮЖКА', 'если было осветление — подбираем иначе'),
               ('q', 'ВОПРОС КЛИЕНТКЕ', 'осветление, химзавивка, нанопластика?'), ('not', 'НЕ БЫЛО?', 'тогда это не требуется'),
               ('imp', 'ЭТО ОЧЕНЬ ВАЖНО', 'осветление · химзавивка · нанопластика')],
        cheat=('БЫЛО ОСВЕТЛЕНИЕ?', 'Катя Стриж',
               (('1', 'Температура утюжка', 'подбираем иначе'), ('2', 'Активатор S+S', 'обязательно'),
                ('3', 'Реконструкция', 'рекомендуем'))),
        chat=[('_q', 0, 'Клиентка с блондом — что спрашиваете первым?', 'l', Q),
              ('no', .1, 'Клиентка: «Нет, не было»', 'l', 'Клиентка'),
              ('imp', .2, 'Это очень важно', 'r', K),
              ('if', .2, 'Если было — иначе подбираем температуру утюжка', 'r', K),
              ('ss', .5, 'Обязательно добавляем активатор S+S и рекомендуем реконструкцию', 'r', K),
              ('not', .1, 'В данном случае это не требуется', 'r', K)],
        myth=('myth', 'На осветлённые — та же схема кератина', 'Было осветление — другая температура, S+S и реконструкция'),
        ad={'a': 'students', 'b': 'course', 'c': 'consult'}),
    'g7': dict(
        cov={'a': L([('Сильный эффект', w_)], [('или комфорт?', w_)], [('Выбери состав', i_)]),
             'b': L([('Тонкие волосы?', w_)], [('Подойдёт любой состав', i_)]),
             'c': L([('Тонкие волосы:', w_)], [('беру Пластику Jkeratin', i_)])},
        bands=[('weak', 'КОМФОРТ', 'более слабый состав — Пластика Jkeratin'), ('strong', 'СИЛЬНЫЙ ЭФФЕКТ', 'Shine или Afro Jkeratin'),
               ('thin', 'ТОНКИЕ ВОЛОСЫ', 'выпрямит любой состав'), ('cl', 'КЛИЕНТКА ВЫБРАЛА', 'комфорт, но подольше'),
               ('cq', 'СПРАШИВАЮ КЛИЕНТКУ', 'длительный эффект или комфорт?'), ('pl', 'ПЛАСТИКА JKERATIN', 'выпрямит тонкие — и комфортно'),
               ('ask', 'ЧТО ВАЖНЕЕ?', 'сильный длительный результат или комфорт')],
        cheat=('КАКОЙ СОСТАВ', 'Катя Стриж',
               (('1', 'Комфорт', 'Пластика Jkeratin'), ('2', 'Сильный эффект', 'Shine или Afro Jkeratin'),
                ('3', 'Тонкие волосы', 'выпрямит любой состав'))),
        chat=[('_q', 0, 'Какой состав брать на тонкие волосы?', 'l', Q),
              ('thin', .1, 'Тонкие волосы выпрямит любой состав', 'r', K),
              ('cq', .3, 'Спрашиваю клиентку: длительный эффект или комфорт во время процедуры?', 'r', K),
              ('cl', .3, 'Комфорт, но чтобы подольше держалось', 'l', 'Клиентка'),
              ('pl', .3, 'Тогда Пластика от Jkeratin', 'r', K),
              ('pl', 3.0, 'Выпрямит тонкие, не сильно вьющиеся — и процедура комфортная', 'r', K)],
        myth=('myth', 'Комфортный состав — значит слабый эффект', 'Пластика Jkeratin отлично выпрямит тонкие — и комфортно'),
        ad={'a': 'leader', 'b': 'consult', 'c': 'course'}),
}
from sp13 import SP13
SP.update(SP13)
GRADE = {'a': ('neutral', 1.0), 'b': ('warm', 1.03), 'c': ('cool', 1.04)}
ADTXT = {'consult': None}


def plaque(kind):
    return consult() if kind == 'consult' else brand(kind, 'cream')


def gen11(ver):
    key, v = ver[:-1], ver[-1]
    sp = SP[key]
    m = Meta2('n' + ver)
    tags = [c['tag'] for c in m.clips]
    sp_end = [c for c in m.clips if c['tag'] != 'tail'][-1]['t1']      # конец речи
    tail0 = sp_end
    e0 = m.dur - 1.6                                                     # зелёная концовка 1,6 с
    cov_end = 3.0
    cov = cover(sp['cov'][v], w=1040, size=118)     # заставка-хук крупно (Катя 23.12: хук должен читаться как заставка)
    S = sp_end
    tgt = dict(intro=cov_end + .15, sub=max(cov_end + 3.4, S * .38), jk=S * .58, ad=S * .78)
    bands = [x for x in sp['bands'] if x[0] in tags and m.T(x[0])[1] - max(m.T(x[0])[0], cov_end + .3) > .6]
    bands.sort(key=lambda x: m.T(x[0])[0])
    items, chs, bl, steps, vd = [], None, [], None, None
    sub = brand('sub_ke', 'ink')
    jk = brand('jk', 'cream')
    adk = sp['ad'][v]

    if v == 'a':
        bl = [(t, band2(str(i + 1), a, b, 'ink')) for i, (t, a, b) in enumerate(bands)]
        steps = [(str(i + 1), max(m.T(t)[0], cov_end + .3), m.T(t)[1]) for i, (t, _, _) in enumerate(bands)]
        want = [(tgt['intro'], 2.8, intro()), (tgt['sub'], 3.0, sub), (tgt['jk'], 3.4, jk), (tgt['ad'], 3.2, plaque(adk))]
        items, _ = vers7.queue(sorted(want, key=lambda w: w[0]), S + .2)
    elif v == 'b':
        items = []
        raw = [[cov_end + .05, 'Отвечает Катя Стриж — технолог с опытом более 13 лет', 'l', KE]]
        for tg, off, txt, side, who in sp['chat']:
            if tg == '_q':
                t0 = cov_end + .06
            elif tg in tags:
                a, b = m.T(tg); t0 = max(min(a + off, b - .4), cov_end + .1)
            else:
                continue
            raw.append([t0, txt, side, who])
        raw += [[tgt['sub'], 'Подпишись на Keratin.Expert — разбираем технику каждый день', 'l', KE],
                [tgt['jk'], 'Любимый бренд Jkeratin — заказывайте у нас по выгодным ценам', 'l', KE]]
        if adk == 'consult':
            raw.append([tgt['ad'], 'Консультация по бренду Jkeratin и техникам — бесплатно, пишите', 'l', KE])
        else:
            l1, l2 = BRAND[adk][1], BRAND[adk][2]
            raw.append([tgt['ad'], f'{l1} — {l2}', 'l', KE])
        raw.sort(key=lambda x: (x[0], 0 if x[3] == KE else (1 if x[3] == Q else 2)))
        for i in range(1, len(raw)):                 # не чаще одного сообщения в 1,7 с
            raw[i][0] = max(raw[i][0], raw[i - 1][0] + 1.7)
        chs = [tuple(c) for c in raw if c[0] < S - .6]
    else:
        kind = sp['myth'][0]
        my, segs = verdict('myth' if kind == 'myth' else 'bad', sp['myth'][1], size=46)
        tr_, _ = verdict('truth' if kind == 'myth' else 'good', sp['myth'][2], size=46)
        # порядок C: представление → миф → правда → подпишись → Jkeratin → карточки → реклама;
        # в коротком ролике длительности сжимаются (не меньше 2 с), лишнее (карточки, реклама) отпадает
        avail = S - .1 - (cov_end + .1)
        core = [('intro', 2.6), ('myth', 3.0), ('truth', 3.2), ('sub', 2.8), ('jk', 3.0)]
        need = sum(d + .15 for _, d in core)
        if avail < need * .7:      # короткий ролик: «Катя Стриж» + «подпишись» одной плашкой, Jkeratin обязательно
            core = [('combo', 2.6), ('myth', 3.0), ('truth', 3.2), ('jk', 3.0)]
            need = sum(d + .15 for _, d in core)
        k_ = min(1.0, avail / need)
        t = cov_end + .1; slots = {}
        for nm, d in core:
            d = max(2.0, d * k_)
            if t + 1.5 > S:
                break
            d = min(d, S - t)
            slots[nm] = (t, t + d); t += d + .15
        items = []
        if 'myth' in slots:
            vd = (my, segs, slots['myth'][0], slots['myth'][1])
        BRAND['intro_sub'] = ('plus', 'Катя Стриж, подпишись', 'технолог с опытом более 13 лет · Keratin.Expert')
        for nm, spr in (('intro', intro()), ('combo', brand('intro_sub', 'ink')), ('truth', tr_), ('sub', sub), ('jk', jk)):
            if nm in slots:
                items.append((slots[nm][0], slots[nm][1], spr))
        want = []
        for tg, a, b in bands:
            ta, tb = m.T(tg)
            want.append((max(ta + .1, t), min(max(2.2, tb - ta - .3), 4.0), ('card', a, b), tb - 1.4))
        want.append((max(t, tgt['ad']), 3.0, plaque(adk), S - 3))
        more, _ = vers7.queue(sorted(want, key=lambda w: w[0]), S + .2, start=t - .25)
        n_ = 0
        for t0_, t1_, spr in more:
            if isinstance(spr, tuple) and spr and spr[0] == 'card':
                n_ += 1; spr = qcard(str(n_), vers7.nice(spr[1]), spr[2])
            items.append((t0_, t1_, spr))

    cheatd = cheat(*sp['cheat']) if v == 'a' else None
    cb = 945

    shift = sp.get('shift', 0)          # практика на весь экран: плашки ниже, на спине клиентки (не на руках)
    R0, R1 = 300, 1150

    def hook(t, fr):                    # заставка: кадр притемнён, хук крупно по центру первые 3 с
        if t < cov_end + .3:
            a = .42 * (1 - clamp(prog(t, cov_end, .3)))
            if a > 0:
                cv2.convertScaleAbs(fr, dst=fr, alpha=1 - a)
            cover_show(fr, cov, t, cov_end)
        return fr

    def fn(t, fr):
        if shift and t < tail0:
            keep = fr[R0:R1].copy(); fr[R0:R1] = fr[R0 + shift:R1 + shift]
            fn0(t, fr)
            drawn = fr[R0:R1].copy(); fr[R0:R1] = keep; fr[R0 + shift:R1 + shift] = drawn
            return hook(t, fr)
        return hook(t, fn0(t, fr))

    def fn0(t, fr):
        if t < tail0:
            if not shift and m.kind(t) not in ('full', 'fullbt'):
                divider(fr)
        else:
            fr = final_dim(fr, t, tail0, .35)
        for tg, spr in bl:
            a, b = m.T(tg)
            a = max(a, cov_end + .3)
            if b - a > .6:
                band2_show(fr, spr, t, a, b - .03)
        if steps:
            al = clamp(prog(t, steps[0][1] - .1, .35)) * (1 - clamp(prog(t, S - .3, .3)))
            progress(fr, t, steps, al, y=40, label='ШАГ', lab_y=62)
        if vd:
            my, segs, a, b = vd
            if a <= t < b + .4:
                slide_in(fr, my, 60, DZ, t, a, b, frm='left')
                strike(fr, 60, DZ, segs, eo3(prog(t, a + 1.2, .7)))
        seq(fr, t, items)
        if chs:
            chat(fr, t, chs, bottom=cb, until=S - .1, typing_d=.4)
        if cheatd and tail0 <= t < e0:
            cheat_show(fr, t, tail0, cheatd[0], cheatd[1], top=330)
        return endcard2_show(fr, t, e0)

    ev = [(cov_end + .15, 'pop'), (e0, 'swish')]
    ev += [(max(m.T(tg)[0], cov_end + .3), 'whoosh') for tg, _ in bl]
    if chs:
        ev += [(c[0], 'blip') for c in chs]
    if vd:
        ev += [(vd[2] + 1.2, 'whoosh'), (vd[3] + .1, 'ding')]
    if cheatd:
        ev.append((tail0 + .1, 'ding'))
    g, sp_ = GRADE[v]
    return m, fn, ev, dict(speed=sp_, grade=g)


if __name__ == '__main__':
    mode = sys.argv[1]
    for k in sys.argv[2:]:
        m, fn, ev, opt = gen11(k)
        if mode == 'sheet':
            ts = [x for x in [0.0, 1.5, 3.3] + list(np.arange(5.0, m.dur, max(1.2, m.dur / 18))) + [m.dur - 2.5, m.dur - .6] if x < m.dur - .1]
            sheet2('n' + k, fn, ts, G2 + f'sheet11_{k}.jpg', scale=.2, per=8)
            print('sheet', k, len(ts), flush=True)
        else:
            os.makedirs(G2 + 'out11', exist_ok=True)
            n = run2('n' + k, fn, ev, G2 + f'out11/{k}.mp4', **opt)
            print('render', k, n, flush=True)
