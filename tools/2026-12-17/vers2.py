# Версии v2 (17.12 вечер): все в формате «Катя + работа» (сплит).
# Обязательно: хук-заголовок с первого кадра (он же обложка), после хука — «Катя Стриж, технолог с опытом более 13 лет»,
# плашка Jkeratin в каждом видео, в конце 1,5 с зелёная плашка «Keratin.Expert».
import sys
sys.path.insert(0, '/home/claude/g2')
from kit import *

def final_dim(fr, t, f0, k=.45):
    p = eo3(prog(t, f0 - .05, .45))
    return blur_dark(fr, p, k) if p > 0 else fr


DZ = 600            # зона «на платье» в верхней половине (y 560–880)
TOPL = 64           # шкала сверху над головой


# ---------- новые фирменные элементы ----------
@functools.lru_cache(None)
def cover(lines, sub=None, w=1000, size=78):
    """хук-заголовок: зелёная фирменная карточка, крупно; lines — кортеж строк, (текст, цвет)"""
    while max(sum(twidth(t, size, 'Black') for t, _ in parts) for parts in lines) > w - 70 and size > 50:
        size -= 2
    lh = int(size * 1.12)
    h = 70 + lh * len(lines) + (70 if sub else 0) + 40
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 44), cgrad(x, 0, 0, w, h, ang=35), x.fill()))
    c.cairo(lambda x: (rr(x, 10, 10, w - 20, h - 20, 36), rgb(x, 'white', .0), x.fill()))
    for i, parts in enumerate(lines):
        tot = sum(twidth(t, size, 'Black') for t, _ in parts)
        xx = (w - tot) / 2
        for t, col in parts:
            c.text(t, xx, 58 + i * lh, size, 'Black', color=C[col])
            xx += twidth(t, size, 'Black')
    if sub:
        ww = twidth(sub, 38, 'ExtraBold') + 60
        c.cairo(lambda x: (rr(x, (w - ww) / 2, h - 108, ww, 66, 33), rgb(x, 'ink', .92), x.fill()))
        c.text(sub, (w - ww) / 2 + 30, h - 98, 38, 'ExtraBold', color=C['white'])
    return c.a


def cover_show(fr, spr, t, t1, y=None):
    """виден полностью с первого кадра (обложка), лёгкое «дыхание», уход вверх"""
    if t >= t1 + .3:
        return
    y = y if y is not None else 960 - spr.shape[0] / 2
    po = clamp(prog(t, t1, .3))
    s = 1 + .015 * math.sin(t * 3.2)
    drop_shadow(fr, (W - spr.shape[1]) / 2, y, spr.shape[1], spr.shape[0], 44, alpha=(1 - po) * .9, blur=26, op=.45)
    blit(fr, spr, W / 2, y + spr.shape[0] / 2 - 60 * ei3(po), 1 - po, s * (1 - .08 * po), anchor=(.5, .5))


@functools.lru_cache(None)
def intro():
    w, h = 960, 150
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 32), rgb(x, 'ink', .94), x.fill()))
    c.cairo(lambda x: (cgrad(x, 24, 25, 100, 100), x.arc(74, 75, 50, 0, 2 * math.pi), x.fill()))
    m = tmask('КС', 40, 'Black'); c.mask(m, 74 - m.shape[1] / 2, 75 - m.shape[0] / 2 - 2, color=C['white'])
    c.text('Катя Стриж', 150, 22, 50, 'Black', color=C['white'])
    c.text('технолог с опытом более 13 лет', 152, 90, 32, 'Bold', color=C['aqual'])
    return c.a


@functools.lru_cache(None)
def consult():
    w, h = 960, 196
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 32), cgrad(x, 0, 0, w, h), x.fill()))
    c.over(emoji('💬', 70), 34, (h - 70) / 2)
    c.text('КОНСУЛЬТАЦИЯ ПО БРЕНДУ', 128, 26, 44, 'Black', color=C['white'])
    c.text('JKERATIN И ТЕХНИКАМ', 128, 78, 44, 'Black', color=C['white'])
    c.text('БЕСПЛАТНО · ПИШИТЕ', 128, 132, 36, 'Black', color=C['ink'])
    return c.a


@functools.lru_cache(None)
def endcard():
    c = Canvas(W, H)
    c.cairo(lambda x: (cgrad(x, 0, 0, W, H, ang=35), x.rectangle(0, 0, W, H), x.fill()))
    def line(txt, y, size, col='white', wgt='Black'):
        c.text(txt, (W - twidth(txt, size, wgt)) / 2, y, size, wgt, color=C[col])
    line('Keratin.', 560, 150)
    line('Expert', 720, 150)
    ww = 560
    c.cairo(lambda x: (rr(x, (W - ww) / 2, 920, ww, 92, 46), rgb(x, 'ink', .92), x.fill()))
    line('since 2013', 934, 54, 'aqual', 'ExtraBold')
    line('Официальный партнёр', 1080, 50, 'white', 'ExtraBold')
    line('бренда Jkeratin', 1144, 50, 'white', 'ExtraBold')
    line('Доставка по всей России', 1250, 44, 'ink', 'ExtraBold')
    return c.a


def endcard_show(fr, t, e0):
    if t < e0:
        return fr
    p = eo3(prog(t, e0, .18))
    blit(fr, endcard(), W / 2, H / 2, p, 1.04 - .04 * p, anchor=(.5, .5))
    return fr


def divider(fr):
    """тонкая фирменная линия на стыке сплита"""
    fr[956:964] = (np.array([178, 212, 24], np.uint8))


def seq(fr, t, items, x=60, y=DZ, frm='left'):
    """очередь плашек в одной зоне: items [(t0, t1, spr)] — не перекрываются по построению"""
    for t0, t1, spr in items:
        slide_in(fr, spr, x, y + (0 if spr.shape[0] > 200 else (280 - spr.shape[0]) / 2), t, t0, t1, frm=frm)


# =====================================================================
def g1(ver):
    m = Meta2(ver)
    h1, h2, h3 = m.T('h1'), m.T('h2'), m.T('h3')
    q = [m.T('q1'), m.T('q2'), m.T('q3')]
    f0, e0 = m.T('final')[0], m.T('endcard')[0]
    v = ver[-1]
    if v == 'a':
        cov = cover(((('3 ВОПРОСА', 'white'),), (('клиентке ', 'ink'), ('ДО', 'white')), (('кератина', 'ink'),)))
    elif v == 'b':
        cov = cover(((('Хороший кератин', 'white'),), (('начинается', 'white'),), (('НЕ с утюжка', 'ink'),)), sub='а с чего? 👇'.replace(' 👇', ''))
    else:
        cov = cover(((('Кератин начинается', 'white'),), (('с утюжка?', 'white'),), (('МИФ', 'ink'),)))
    bq = [band('01', 'СОХРАНИТЬ ОБЪЁМ?'), band('02', 'ТОЛЩИНА ВОЛОС'), band('03', 'ОСВЕТЛЕНИЕ · ХИМИЯ · НАНО')]
    bh3 = band(None, '3 ВОПРОСА КЛИЕНТКЕ ДО КЕРАТИНА')
    jk, order = brand('jk', 'cream'), order_pill()
    items, steps, chs, cheatd = [], None, None, None
    if v == 'a':
        hints = [hint('Хочет ли она сохранить объём волос?', emo='💭'), hint('Определяю толщину — чтобы понять, какой состав идеально подойдёт', emo='🖐️'),
                 hint('Было ли осветление, химическая завивка или нанопластика? Это очень важно', emo='❗')]
        items = [(h3[0] + .05, h3[1] - .2, intro()), (q[0][0] + .2, q[0][1] - .2, hints[0]), (q[1][0] + .2, q[1][0] + 3.3, hints[1]),
                 (q[1][0] + 3.5, q[1][1] - .15, brand('share', 'cream')), (q[2][0] + .2, q[2][0] + 4.1, hints[2]),
                 (q[2][0] + 4.3, q[2][1] - .1, brand('sub_katya', 'ink'))]
        steps = [(str(i + 1), q[i][0], q[i][1]) for i in range(3)]
        cheatd = cheat('3 ВОПРОСА', 'до кератина · Катя Стриж', (('1', 'Сохранить объём?', 'хочет ли она сохранить объём волос'),
                                                              ('2', 'Толщина волос', 'чтобы понять, какой состав идеально подойдёт'),
                                                              ('3', 'Осветление? Химия?', 'было ли осветление, химическая завивка или нанопластика')))
    elif v == 'b':
        items = [(h3[0] + .05, h3[0] + 2.6, intro())]
        chs = [(h3[0] + 2.9, 'Какие вопросы я задаю клиентке, чтобы получился самый крутой кератин?', 'r', 'Катя Стриж'),
               (q[0][0] + .2, '1. Хотите сохранить объём волос?', 'l', 'Вопрос клиентке'),
               (q[1][0] + .2, '2. Определяю толщину волос → какой состав подойдёт', 'r', 'Катя Стриж'),
               (q[2][0] + .2, '3. Было осветление, химическая завивка или нанопластика?', 'l', 'Вопрос клиентке'),
               (q[2][1] - 1.6, 'Это очень важно!', 'r', 'Катя Стриж')]
    else:
        qc = [qcard('1', 'Сохранить объём?', 'хочет ли она сохранить объём волос'), qcard('2', 'Толщина волос', 'чтобы понять, какой состав подойдёт'),
              qcard('3', 'Было осветление?', 'химическая завивка или нанопластика')]
        tr_, _ = verdict('truth', 'Начинается с разговора с клиенткой', size=46)
        items = [(h2[0] - .05, h3[0] + 1.6, tr_), (h3[0] + 1.8, h3[1] - .15, intro()), (q[0][0] + .1, q[0][1] - .15, qc[0]),
                 (q[1][0] + .1, q[1][1] - .15, qc[1]), (q[2][0] + .1, q[2][0] + 4.0, qc[2]), (q[2][0] + 4.2, q[2][1] - .1, brand('first180', 'cream'))]
    fin_name = dark_bar([('Катя Стриж', 'white')], 84, padx=44)

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        if t < f0:
            divider(fr)
        # хук-обложка
        cover_show(fr, cov, t, (h2[1] if v != 'c' else h1[1]) - .1)
        if v != 'c':
            if h3[0] <= t < h3[1]:
                band_show(fr, bh3, t, h3[0], h3[1] - .03)
            for i in range(3):
                band_show(fr, bq[i], t, q[i][0], q[i][1] - .03)
        if steps:
            a = clamp(prog(t, q[0][0] - .1, .35)) * (1 - clamp(prog(t, f0 - .3, .3)))
            progress(fr, t, steps, a, y=40, label='ВОПРОС', lab_y=62)
        seq(fr, t, items)
        if chs:
            chat(fr, t, chs, bottom=DZ + 290, until=f0 - .2, typing_d=.35)
        # финал: Jkeratin в самом видео
        if f0 <= t < e0:
            if cheatd:
                cheat_show(fr, t, f0, cheatd[0], cheatd[1], top=230)
                slide_in(fr, jk, (W - jk.shape[1]) / 2, 1400, t, f0 + .9, e0 + .2, frm='up')
            else:
                p = eo3(prog(t, f0 + .1, .45))
                blit(fr, fin_name, W / 2 - fin_name.shape[1] / 2, 520 + 40 * (1 - p), p)
                slide_in(fr, jk, (W - jk.shape[1]) / 2, 700, t, f0 + .3, e0 + .2, frm='up')
                if v == 'b':
                    slide_in(fr, consult(), 60, 880, t, f0 + .6, e0 + .2, frm='up')
                    slide_in(fr, order, (W - 430) / 2, 1110, t, f0 + 1.0, e0 + .2, frm='pop')
                else:
                    slide_in(fr, order, (W - 430) / 2, 870, t, f0 + .6, e0 + .2, frm='pop')
                    slide_in(fr, brand('course', 'cream'), (W - brand('course', 'cream').shape[1]) / 2, 990, t, f0 + .9, e0 + .2, frm='up')
        return endcard_show(fr, t, e0)

    ev = [(h3[0], 'swish')] + [(x[0], 'whoosh') for x in q] + [(f0, 'whoosh'), (f0 + .7, 'ding'), (e0, 'swish')]
    if chs:
        ev += [(x[0], 'blip') for x in chs]
    opt = dict(a=dict(speed=1.0, grade='neutral'), b=dict(speed=1.04, grade='warm'), c=dict(speed=1.02, grade='cool'))[v]
    return m, fn, ev, opt


# =====================================================================
def g2(ver):
    m = Meta2(ver)
    v = ver[-1]
    tg = {c['tag'] for c in m.clips}
    T_ = m.T
    TY = [T_('thin'), T_('mid'), T_('thick')]
    f0, e0 = T_('final')[0], T_('endcard')[0]
    end = T_('end')
    bands = [band(None, 'ТОНКИЕ', right=1, icon='thin'), band(None, 'СРЕДНИЕ', right=2, icon='mid'), band(None, 'ПЛОТНЫЕ', right=3, icon='thick')]
    hints = [hint('Не ощущаются, как паутинка → легко выпрямятся, эффект держится отлично', emo='🕸️'),
             hint('Ощущаются между пальчиками → нормальная толщина', emo='🖐️'),
             hint('Перекатываются как брёвнышки → нужен сильный состав', emo='🪵')]
    jk, order = brand('jk', 'cream'), order_pill()
    rh = hint('Берём прядку и катаем волоски между пальцами', emo='👌')
    chs, steps, cheatd = None, None, None
    if v == 'a':
        hook, why, any_, take, roll = T_('hook'), T_('why'), T_('any'), T_('take'), T_('roll')
        cov = cover(((('Эта ошибка —', 'white'),), (('и кератин', 'white'),), (('сойдёт быстрее', 'ink'),)))
        cov_end = max(3.0, hook[1] + .4)
        items = [(why[0] + .5, why[1] - .1, intro()), (any_[0] + .1, any_[0] + 4.3, consult()), (any_[0] + 4.5, any_[1] - .15, brand('sub_ke', 'ink')),
                 (take[0] + .05, take[1] - .1, brand('since_ke', 'cream')), (roll[0] + .1, roll[1] - .15, rh)] + \
                [(TY[i][0] + .3, TY[i][1] - .25, hints[i]) for i in range(3)] + [(end[0] + .05, end[1] - .1, jk)]
        steps = [('1', take[0], take[1]), ('2', roll[0], roll[1]), ('3', TY[0][0], TY[2][1])]
        cheatd = cheat('ТОЛЩИНА ВОЛОСА', 'какой состав брать · Катя Стриж', (('thin', 'ТОНКИЕ', 'как паутинка — легко выпрямятся, эффект держится отлично'),
                                                                         ('mid', 'СРЕДНИЕ', 'ощущаются между пальчиками — нормальная толщина'),
                                                                         ('thick', 'ПЛОТНЫЕ', 'как брёвнышки — нужен сильный состав')))
    elif v == 'b':
        hook, why, take, roll = T_('hook'), T_('why'), T_('take'), T_('roll')
        cov = cover(((('Кератин держится', 'white'),), (('мало?', 'white'),), (('Катай прядь так', 'ink'),)))
        cov_end = max(3.0, why[0] + .6)
        items = [(cov_end + .2, take[1] - .1, intro()), (roll[0] + .1, roll[1] - .15, rh), (end[0] + .05, end[1] - .1, jk)]
        chs = [(TY[0][0] + .2, 'Не ощущаются, как паутинка', 'l', 'Тест пальцами'),
               (TY[0][0] + 3.6, '→ тонкие: легко выпрямятся, эффект держится отлично', 'r', 'Катя Стриж'),
               (TY[1][0] + .2, 'Ощущаются между пальчиками', 'l', 'Тест пальцами'),
               (TY[1][0] + 4.0, '→ средние, нормальная толщина', 'r', 'Катя Стриж'),
               (TY[2][0] + .2, 'Перекатываются как брёвнышки', 'l', 'Тест пальцами'),
               (TY[2][0] + 3.6, '→ плотные: нужен сильный состав', 'r', 'Катя Стриж')]
    else:
        or1, hook, why, take, roll = T_('or1'), T_('hook'), T_('why'), T_('take'), T_('roll')
        cov = cover(((('Волосы катаются', 'white'),), (('как брёвнышки?', 'white'),), (('Не бери слабый состав', 'ink'),)))
        cov_end = 3.0
        good, _ = verdict('good', 'Сильный состав на плотных = длительный эффект', size=44)
        bad2 = hint('Не абсолютно прямые, эффект сойдёт быстрее', size=40, fill='ink', tcol='white', emo='⚠️')
        items = [(cov_end + .2, or1[1] - .1, bad2), (end[0], end[1] - .1, good), (hook[0] + .05, why[1] - .1, intro()),
                 (take[0] + .05, take[1] - .1, brand('students', 'cream')), (roll[0] + .1, roll[1] - .15, rh)] + \
                [(TY[0][0] + .3, TY[0][1] - .25, hints[0]), (TY[1][0] + .3, TY[1][0] + 4.3, hints[1]),
                 (TY[1][0] + 4.5, TY[1][1] - .2, jk), (TY[2][0] + .3, TY[2][1] - .25, hints[2])]
    fin_name = dark_bar([('Катя Стриж', 'white')], 84, padx=44)
    sumc = Canvas(940, 300)
    sumc.cairo(lambda x: (rr(x, 0, 0, 940, 300, 38), rgb(x, 'cream', .98), x.fill()))
    sumc.text('ПЛОТНЫЕ ВОЛОСЫ', 50, 40, 58, 'Black', img='grad')
    sumc.text('сильный состав =', 52, 130, 50, 'ExtraBold', color=C['ink'])
    sumc.text('длительный эффект', 52, 200, 50, 'ExtraBold', color=C['ink'])

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        if t < f0:
            divider(fr)
        cover_show(fr, cov, t, cov_end)
        for i in range(3):
            band_show(fr, bands[i], t, TY[i][0], TY[i][1] - .03)
        if steps:
            a = clamp(prog(t, steps[0][1] - .1, .35)) * (1 - clamp(prog(t, end[0] - .3, .3)))
            progress(fr, t, steps, a, y=40, label='ШАГ', lab_y=62)
        seq(fr, t, items)
        if chs and TY[0][0] <= t < TY[2][1]:
            chat(fr, t, chs, bottom=DZ + 290, until=TY[2][1] - .2, typing_d=.35)
        if f0 <= t < e0:
            if cheatd:
                cheat_show(fr, t, f0, cheatd[0], cheatd[1], top=230)
                slide_in(fr, order, (W - 430) / 2, 1420, t, f0 + .9, e0 + .2, frm='pop')
            elif v == 'b':
                p = eo3(prog(t, f0 + .1, .45))
                drop_shadow(fr, 70, 480 + 60 * (1 - p), 940, 300, 38, alpha=p)
                blit(fr, sumc.a, 70, 480 + 60 * (1 - p), p)
                slide_in(fr, brand('share', 'cream'), 70, 830, t, f0 + .4, e0 + .2, frm='up')
                slide_in(fr, brand('sub_katya', 'ink'), 70, 990, t, f0 + .7, e0 + .2, frm='up')
            else:
                p = eo3(prog(t, f0 + .1, .45))
                blit(fr, fin_name, W / 2 - fin_name.shape[1] / 2, 560 + 40 * (1 - p), p)
                c_ = brand('course', 'cream')
                slide_in(fr, c_, (W - c_.shape[1]) / 2, 740, t, f0 + .4, e0 + .2, frm='up')
                s_ = brand('sub_ke', 'ink')
                slide_in(fr, s_, (W - s_.shape[1]) / 2, 900, t, f0 + .7, e0 + .2, frm='up')
        return endcard_show(fr, t, e0)

    ev = [(x[0], 'whoosh') for x in TY] + [(f0, 'whoosh'), (f0 + .7, 'ding'), (e0, 'swish')]
    if chs:
        ev += [(x[0], 'blip') for x in chs]
    opt = dict(a=dict(speed=1.03, grade='fresh'), b=dict(speed=1.0, grade='warm'), c=dict(speed=1.05, grade='cool'))[v]
    return m, fn, ev, opt


V2 = {k: (lambda k=k: (g1 if k.startswith('g1') else g2)(k)) for k in ['g1a', 'g1b', 'g1c', 'g2a', 'g2b', 'g2c']}

if __name__ == '__main__':
    mode = sys.argv[1]
    for k in sys.argv[2:]:
        m, fn, ev, opt = V2[k]()
        if mode == 'sheet':
            ts = [0.0, 1.0] + list(np.arange(2.5, m.dur, max(1.2, m.dur / 22))) + [m.dur - 1.0]
            sheet2(k, fn, ts, G2 + f'sheet2_{k}.jpg', scale=.2, per=8)
            print('sheet', k, len(ts))
        else:
            n = run2(k, fn, ev, G2 + f'out/{k}.mp4', **opt)
            print('render', k, n, flush=True)
