# Шесть версий: g1a/g1b/g1c (6180 «3 вопроса до кератина»), g2a/g2b/g2c (6183 «толщина волоса»)
import sys
sys.path.insert(0, '/home/claude/g2')
from kit import *

TOPY = 190          # верхняя зона над головой
LOWY = 1240         # плашки бренда в нижней зоне (субтитры ниже, с 1390)
SUBY = 1440
DRESS = 600         # зона «на платье» в верхней половине сплита


def talkish(m, t):
    return m.kind(t) == 'talk'


def final_dim(fr, t, f0, k=.45):
    p = eo3(prog(t, f0 - .05, .45))
    return blur_dark(fr, p, k) if p > 0 else fr


# =====================================================================
def g1a():
    m = Meta2('g1a')
    m._chs = chunks(m.words)
    h1, h2, h3 = m.T('h1'), m.T('h2'), m.T('h3')
    q = [m.T('q1'), m.T('q2'), m.T('q3')]
    f0 = m.T('final')[0]
    b_h1 = band(None, 'ХОРОШИЙ КЕРАТИН — НЕ С УТЮЖКА')
    b_h2 = band(None, '…А С РАЗГОВОРА')
    bq = [band('01', 'СОХРАНИТЬ ОБЪЁМ?'), band('02', 'ТОЛЩИНА ВОЛОС'), band('03', 'ОСВЕТЛЕНИЕ · ХИМИЯ · НАНО')]
    hints = [hint('Хочет ли она сохранить объём волос?', emo='💭'), hint('Определяю толщину — чтобы понять, какой состав идеально подойдёт', emo='🖐️'),
             hint('Было ли осветление, химическая завивка или нанопластика? Это очень важно', emo='❗')]
    title = Canvas(960, 250)
    title.cairo(lambda x: (rr(x, 0, 0, 960, 250, 34), rgb(x, 'cream', .97), x.fill(), x.save(), rr(x, 0, 0, 960, 250, 34), x.clip(),
                           cgrad(x, 0, 0, 16, 250), x.rectangle(0, 0, 16, 250), x.fill(), x.restore()))
    title.text('3 ВОПРОСА КЛИЕНТКЕ', 50, 40, 66, 'Black', img='grad')
    title.text('которые я задаю до кератина 👇'.replace(' 👇', ''), 52, 130, 44, 'Bold', color=C['ink'])
    title.over(emoji('👇', 54), 52 + twidth('которые я задаю до кератина', 44, 'Bold') + 14, 128)
    since = brand('since', 'ink')
    share, subk = brand('share', 'cream'), brand('sub_katya', 'ink')
    ch_spr, ch_h = cheat('3 ВОПРОСА', 'до кератина · Катя Стриж', (('1', 'Сохранить объём?', 'хочет ли она сохранить объём волос'),
                                                                  ('2', 'Толщина волос', 'чтобы понять, какой состав идеально подойдёт'),
                                                                  ('3', 'Осветление? Химия?', 'было ли осветление, химическая завивка или нанопластика')))
    foot = brand('share', 'ink')
    steps = [('1', q[0][0], q[0][1]), ('2', q[1][0], q[1][1]), ('3', q[2][0], q[2][1])]

    def fn(t, fr):
        fr = final_dim(fr, t, f0)
        if t < h2[0]:
            blit(fr, b_h1, 0, BY, clipw=max(1, W * eo3(prog(t, 0, .35))))
        elif t < h2[1]:
            blit(fr, b_h1 if prog(t, h2[0], .3) < 1 else b_h2, 0, BY)
            blit(fr, b_h2, 0, BY, clipw=max(1, W * eo3(prog(t, h2[0], .3))))
        slide_in(fr, since, 60, DRESS + 120, t, .25, h2[1] - .3, frm='left')
        # 3 вопроса
        pi, po, v = life(t, h3[0] + .05, h3[1] - .25, .45, .3)
        if v:
            drop_shadow(fr, 60, TOPY - 10 - 30 * ei3(po), 960, 250, 34, alpha=(1 - po) * clamp(pi * 2))
            blit(fr, title.a, 60, TOPY - 10 - 30 * ei3(po), 1 - po, cliph=250 * eo3(pi))
        if h3[0] <= t < h3[1]:
            subs(fr, t, m, y=SUBY)
        # шкала вопросов
        a = clamp(prog(t, q[0][0] - .1, .35)) * (1 - clamp(prog(t, f0 - .3, .3)))
        progress(fr, t, steps, a, y=70, label='ВОПРОС', lab_y=96)
        for i in range(3):
            band_show(fr, bq[i], t, q[i][0], q[i][1] - .03)
        # подсказки и бренд на платье — по очереди, без наложений
        slide_in(fr, hints[0], 60, DRESS, t, q[0][0] + .25, q[0][1] - .2, frm='up')
        slide_in(fr, hints[1], 60, DRESS, t, q[1][0] + .25, q[1][0] + 3.3, frm='up')
        slide_in(fr, share, 60, DRESS + 120, t, q[1][0] + 3.6, q[1][1] - .2, frm='left')
        slide_in(fr, hints[2], 60, DRESS, t, q[2][0] + .25, q[2][0] + 4.0, frm='up')
        slide_in(fr, subk, 60, DRESS + 120, t, q[2][0] + 4.3, q[2][1] - .15, frm='left')
        cheat_show(fr, t, f0, ch_spr, ch_h, foot=foot, top=260)
        return fr

    ev = [(0, 'whoosh'), (h2[0], 'swish'), (.25, 'pop'), (h3[0] + .05, 'swish')] + [(x[0], 'whoosh') for x in q] + \
         [(q[1][0] + 3.6, 'pop'), (q[2][0] + 4.3, 'pop'), (f0, 'whoosh'), (f0 + .7, 'ding')]
    return m, fn, ev, dict(speed=1.0, grade='neutral')


# =====================================================================
def g1b():
    m = Meta2('g1b')
    h1, h2, h3 = m.T('h1'), m.T('h2'), m.T('h3')
    q1, q2a, q2b, q3 = m.T('q1'), m.T('q2a'), m.T('q2b'), m.T('q3')
    f0 = m.T('final')[0]
    hk1 = dark_bar([('Хороший кератин', 'white')], 70, padx=36)
    hk2 = dark_bar([('начинается ', 'white'), ('НЕ с утюжка', 'aqual')], 62, padx=36)
    xx = Canvas(hk2.shape[1] + 90, hk2.shape[0]); xx.over(hk2, 0, 0); xx.over(emoji('❌', 64), hk2.shape[1] + 14, (hk2.shape[0] - 64) / 2)
    hk3 = dark_bar([('…а с разговора ', 'white')], 62, padx=36)
    h3c = Canvas(hk3.shape[1] + 80, hk3.shape[0]); h3c.over(hk3, 0, 0); h3c.over(emoji('💬', 62), hk3.shape[1] + 8, (hk3.shape[0] - 62) / 2)
    stud, subke, jk = brand('students', 'glass'), brand('sub_ke', 'ink'), brand('jk', 'cream')
    top_hint = hint('Определяю толщину волос — так понимаю, какой состав идеально подойдёт', emo='🖐️', fill='white')
    msgs = [(h3[0] + .45, 'Какие вопросы я задаю клиентке, чтобы получился самый крутой кератин?', 'r', 'Катя Стриж'),
            (q1[0] + .2, '1. Хотите сохранить объём волос?', 'l', 'Вопрос клиентке'),
            (q2a[0] + .2, '2. Определяю толщину волос → какой состав подойдёт', 'r', 'Катя Стриж'),
            (q3[0] + .2, '3. Было осветление, химическая завивка или нанопластика?', 'l', 'Вопрос клиентке'),
            (q3[1] - 1.6, 'Это очень важно!', 'r', 'Катя Стриж')]
    fin_name = dark_bar([('Катя Стриж', 'white')], 84, padx=44)

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        # хук на крупном плане утюжка
        if t < h1[1] + .2:
            for spr, y, t0 in [(hk1, TOPY, .0), (xx.a, TOPY + 150, .35)]:
                pi, po, v = life(t, t0, h1[1] - .05, .35, .25)
                if v:
                    blit(fr, spr, 60, y, 1, clipw=spr.shape[1] * (eo3(pi) if po == 0 else 1 - ei3(po)))
        slide_in(fr, h3c.a, 60, LOWY + 60, t, h2[0] + .02, h2[1] - .1, frm='pop')
        # переписка (в нижней зоне, только на говорящих кадрах)
        if not (q2b[0] - .1 <= t < q2b[1]) and h3[0] <= t < f0:
            mm = [x for x in msgs if not (q2b[0] <= x[0] < q2b[1])]
            chat(fr, t, mm, bottom=1580, until=f0 - .2)
        slide_in(fr, top_hint, 60, TOPY, t, q2b[0] + .05, q2b[1] - .15, frm='up')
        slide_in(fr, stud, 60, TOPY, t, h3[0] + .3, q1[1] - .3, frm='left')
        slide_in(fr, subke, 60, TOPY, t, q3[0] + 2.2, q3[1] - .2, frm='left')
        if t >= f0:
            p = eo3(prog(t, f0 + .1, .45))
            blit(fr, fin_name, W / 2 - fin_name.shape[1] / 2, 640 + 40 * (1 - p), p)
            slide_in(fr, jk, (W - jk.shape[1]) / 2, 840, t, f0 + .35, 99, frm='up')
            slide_in(fr, order_pill(), (W - 430) / 2, 1010, t, f0 + .8, 99, frm='pop')
            shine(fr, (W - 430) / 2, 1010, 430, 78, 39, prog(t, f0 + 1.4, .6), .5)
        return fr

    ev = [(0, 'swish'), (.35, 'swish'), (h2[0], 'pop')] + [(x[0], 'blip') for x in msgs] + \
         [(q2b[0], 'swish'), (h3[0] + .3, 'pop'), (q3[0] + 2.2, 'pop'), (f0, 'whoosh'), (f0 + .8, 'ding')]
    return m, fn, ev, dict(speed=1.04, grade='warm')


# =====================================================================
def g1c():
    m = Meta2('g1c')
    m._chs = chunks(m.words)
    h1, h2, h3 = m.T('h1'), m.T('h2'), m.T('h3')
    q1, q2a, q2b, q3a, q3b = m.T('q1'), m.T('q2a'), m.T('q2b'), m.T('q3a'), m.T('q3b')
    f0 = m.T('final')[0]
    my, my_seg = verdict('myth', 'Кератин начинается с утюжка')
    tr_, _ = verdict('truth', 'Начинается с разговора с клиенткой')
    t_ne = m.word_t('не', 0.5) or 1.0
    f180 = brand('first180', 'glass')
    qc = [qcard('1', 'Сохранить объём?', 'хочет ли она сохранить объём волос'), qcard('2', 'Толщина волос', 'чтобы понять, какой состав подойдёт'),
          qcard('3', 'Было осветление?', 'химическая завивка или нанопластика')]
    subk = brand('sub_katya', 'ink')
    course = brand('course', 'cream')
    fin_name = dark_bar([('Катя Стриж', 'white')], 84, padx=44)
    fin_sub = dark_bar([('эксперт по кератину', 'aqual')], 40, padx=30, fill='ink')

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        pi, po, v = life(t, 0, h1[1] - .02, .35, .2)
        if v:
            blit(fr, my, 60, TOPY, 1 - po, cliph=my.shape[0] * eo3(pi))
            strike(fr, 60, TOPY, my_seg, eo3(prog(t, t_ne, .45)))
        slide_in(fr, tr_, 60, LOWY - 20, t, h2[0], h2[1] + .5, frm='pop')
        ok = lambda tt: talkish(m, tt)
        if h3[0] + .5 < t < q3a[1]:
            subs(fr, t, m, y=SUBY, ok=ok)
        slide_in(fr, f180, 60, TOPY, t, h3[0] + .1, h3[1] - .2, frm='left')
        for i, (a, b) in enumerate([(q1[0], q1[1]), (q2a[0], q2b[1]), (q3a[0], q3b[1])]):
            slide_in(fr, qc[i], 60, TOPY, t, a + .05, b - .15, frm='pop')
        slide_in(fr, subk, 60, LOWY + 60, t, q3b[0] + .1, q3b[1] - .1, frm='left')
        if t >= f0:
            p = eo3(prog(t, f0 + .1, .45))
            blit(fr, fin_name, W / 2 - fin_name.shape[1] / 2, 600 + 40 * (1 - p), p)
            blit(fr, fin_sub, W / 2 - fin_sub.shape[1] / 2, 760 + 40 * (1 - p), p)
            slide_in(fr, course, (W - course.shape[1]) / 2, 900, t, f0 + .45, 99, frm='up')
        return fr

    ev = [(0, 'swish'), (t_ne, 'tick'), (h2[0], 'ding'), (h3[0] + .1, 'pop')] + [(x, 'pop') for x in (q1[0], q2a[0], q3a[0])] + \
         [(q3b[0] + .1, 'pop'), (f0, 'whoosh'), (f0 + .45, 'ding')]
    return m, fn, ev, dict(speed=1.02, grade='cool')


# =====================================================================
def g2a():
    m = Meta2('g2a')
    m._chs = chunks(m.words)
    hook, why, any_, take, roll = m.T('hook'), m.T('why'), m.T('any'), m.T('take'), m.T('roll')
    TY = [m.T('thin'), m.T('mid'), m.T('thick')]
    end = m.T('end'); f0 = m.T('final')[0]
    hk1 = dark_bar([('Тонкие, средние ', 'white'), ('или плотные?', 'aqual')], 58, padx=32)
    hk2b = dark_bar([('Определи пальцами', 'white')], 58, padx=32)
    hk2 = Canvas(hk2b.shape[1] + 80, hk2b.shape[0]); hk2.over(hk2b, 0, 0); hk2.over(emoji('👇', 60), hk2b.shape[1] + 10, (hk2b.shape[0] - 60) / 2)
    ttl = dark_bar([('Толщина волоса = ', 'white'), ('выбор состава', 'aqual')], 48)
    since, subke, jk = brand('since_ke', 'glass'), brand('sub_ke', 'ink'), brand('jk', 'ink')
    bands = [band(None, 'ТОНКИЕ', right=1, icon='thin'), band(None, 'СРЕДНИЕ', right=2, icon='mid'), band(None, 'ПЛОТНЫЕ', right=3, icon='thick')]
    hints = [hint('Не ощущаются, как паутинка → легко выпрямятся, эффект держится отлично', emo='🕸️'),
             hint('Ощущаются между пальчиками → нормальная толщина', emo='🖐️'),
             hint('Перекатываются как брёвнышки → нужен сильный состав', emo='🪵')]
    rh = hint('Берём прядку и катаем волоски между пальцами', emo='👌')
    steps = [('1', take[0], take[1]), ('2', roll[0], roll[1]), ('3', TY[0][0], TY[2][1])]
    ch_spr, ch_h = cheat('ТОЛЩИНА ВОЛОСА', 'какой состав брать · Катя Стриж', (('thin', 'ТОНКИЕ', 'как паутинка — легко выпрямятся, эффект держится отлично'),
                                                                             ('mid', 'СРЕДНИЕ', 'ощущаются между пальчиками — нормальная толщина'),
                                                                             ('thick', 'ПЛОТНЫЕ', 'как брёвнышки — нужен сильный состав')))
    ok = lambda tt: talkish(m, tt)

    def fn(t, fr):
        fr = final_dim(fr, t, f0)
        for spr, y, t0 in [(hk1, TOPY, 0), (hk2.a, TOPY + 130, .3)]:
            pi, po, v = life(t, t0, hook[1] - .05, .35, .25)
            if v:
                blit(fr, spr, 60, y, 1, clipw=spr.shape[1] * (eo3(pi) if po == 0 else 1 - ei3(po)))
        slide_in(fr, ttl, 60, TOPY, t, why[0] + .05, why[1] - .2, frm='wipe')
        slide_in(fr, since, 60, TOPY, t, any_[0] + .1, any_[0] + 4.2, frm='left')
        slide_in(fr, subke, 60, TOPY, t, any_[0] + 4.5, any_[1] - .2, frm='left')
        if t < TY[0][0] or end[0] <= t < f0:
            subs(fr, t, m, y=SUBY, ok=ok)
        a = clamp(prog(t, take[0] - .1, .35)) * (1 - clamp(prog(t, end[0] - .3, .3)))
        progress(fr, t, steps, a, y=70, label='ШАГ', lab_y=96)
        slide_in(fr, rh, 60, 180, t, roll[0] + .1, roll[1] - .15, frm='up')
        for i in range(3):
            band_show(fr, bands[i], t, TY[i][0], TY[i][1] - .03)
            slide_in(fr, hints[i], 60, DRESS, t, TY[i][0] + .3, TY[i][1] - .25, frm='up')
        slide_in(fr, jk, 60, TOPY, t, end[0] + .05, end[1] - .1, frm='left')
        slide_in(fr, order_pill(), 60, TOPY + 150, t, end[0] + .5, end[1] - .1, frm='pop')
        cheat_show(fr, t, f0, ch_spr, ch_h, top=300)
        return fr

    ev = [(0, 'swish'), (.3, 'swish'), (why[0], 'swish'), (any_[0] + .1, 'pop'), (any_[0] + 4.5, 'pop'), (roll[0], 'swish')] + \
         [(x[0], 'whoosh') for x in TY] + [(end[0], 'pop'), (end[0] + .5, 'pop'), (f0, 'whoosh'), (f0 + .7, 'ding')]
    return m, fn, ev, dict(speed=1.03, grade='fresh')


# =====================================================================
def g2b():
    m = Meta2('g2b')
    hook, why, take, roll = m.T('hook'), m.T('why'), m.T('take'), m.T('roll')
    TY = [m.T('thin'), m.T('mid'), m.T('thick')]
    end = m.T('end'); f0 = m.T('final')[0]
    lead, share, subk = brand('leader', 'glass'), brand('share', 'cream'), brand('sub_katya', 'ink')
    bands = [band(None, 'ТОНКИЕ', right=1, icon='thin'), band(None, 'СРЕДНИЕ', right=2, icon='mid'), band(None, 'ПЛОТНЫЕ', right=3, icon='thick')]
    hk = band(None, 'КАК ОПРЕДЕЛИТЬ ТОЛЩИНУ?')
    m1 = [(hook[0] + .15, 'Какой состав брать? Сначала — тест пальцами', 'r', 'Катя Стриж')]
    m2 = [(TY[0][0] + .2, 'Не ощущаются, как паутинка', 'l', 'Тест пальцами'),
          (TY[0][0] + 3.6, '→ тонкие: легко выпрямятся, эффект держится отлично', 'r', 'Катя Стриж'),
          (TY[1][0] + .2, 'Ощущаются между пальчиками', 'l', 'Тест пальцами'),
          (TY[1][0] + 4.0, '→ средние, нормальная толщина', 'r', 'Катя Стриж'),
          (TY[2][0] + .2, 'Перекатываются как брёвнышки', 'l', 'Тест пальцами'),
          (TY[2][0] + 3.6, '→ плотные: нужен сильный состав', 'r', 'Катя Стриж')]
    m3 = [(why[0] + .1, 'Это важно, чтобы понять, какой состав использовать', 'r', 'Катя Стриж')]
    rh = hint('Берём прядку и катаем волоски между пальцами', emo='👌')
    sumc = Canvas(940, 300)
    sumc.cairo(lambda x: (rr(x, 0, 0, 940, 300, 38), rgb(x, 'cream', .98), x.fill()))
    sumc.text('ПЛОТНЫЕ ВОЛОСЫ', 50, 40, 58, 'Black', img='grad')
    sumc.text('сильный состав =', 52, 130, 50, 'ExtraBold', color=C['ink'])
    sumc.text('длительный эффект', 52, 200, 50, 'ExtraBold', color=C['ink'])
    ok = lambda tt: talkish(m, tt)
    m._chs = chunks(m.words)

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        band_show(fr, hk, t, 0, hook[1] - .03)
        chat(fr, t, m1, bottom=DRESS + 290, until=hook[1] - .1, typing_d=.15)
        chat(fr, t, m3, bottom=1580, until=why[1] - .15, typing_d=.3)
        slide_in(fr, lead, 60, TOPY, t, why[0] + .2, take[1] - .15, frm='left')
        if take[0] <= t < take[1]:
            subs(fr, t, m, y=SUBY)
        slide_in(fr, rh, 60, 180, t, roll[0] + .1, roll[1] - .15, frm='up')
        for i in range(3):
            band_show(fr, bands[i], t, TY[i][0], TY[i][1] - .03)
        if TY[0][0] <= t < TY[2][1]:
            chat(fr, t, m2, bottom=DRESS + 290, until=TY[2][1] - .2, typing_d=.35)
        if end[0] <= t < f0:
            subs(fr, t, m, y=SUBY, ok=ok)
        slide_in(fr, share, 60, TOPY, t, end[0] + .1, end[1] - .1, frm='left')
        if t >= f0:
            p = eo3(prog(t, f0 + .1, .45))
            drop_shadow(fr, 70, 560 + 60 * (1 - p), 940, 300, 38, alpha=p)
            blit(fr, sumc.a, 70, 560 + 60 * (1 - p), p)
            slide_in(fr, subk, (W - subk.shape[1]) / 2, 920, t, f0 + .5, 99, frm='up')
        return fr

    ev = [(0, 'whoosh'), (hook[0] + .15, 'blip'), (why[0] + .1, 'blip'), (why[0] + .2, 'pop'), (roll[0], 'swish')] + \
         [(x[0], 'blip') for x in m2] + [(x[0], 'whoosh') for x in TY] + [(end[0] + .1, 'pop'), (f0, 'whoosh'), (f0 + .5, 'ding')]
    return m, fn, ev, dict(speed=1.0, grade='warm')


# =====================================================================
def g2c():
    m = Meta2('g2c')
    m._chs = chunks(m.words)
    or1, end, hook, why, take, roll = m.T('or1'), m.T('end'), m.T('hook'), m.T('why'), m.T('take'), m.T('roll')
    thin, thin2, mid, thick = m.T('thin'), m.T('thin2'), m.T('mid'), m.T('thick')
    f0 = m.T('final')[0]
    bad, _ = verdict('bad', 'Плотные волосы без сильного состава', size=48)
    bad2 = hint('не абсолютно прямые, эффект сойдёт быстрее', size=36, fill='ink', tcol='white', emo='⚠️')
    good, _ = verdict('good', 'Сильный состав на плотных = длительный эффект', size=48)
    q = dark_bar([('Как определить ', 'white'), ('толщину?', 'aqual')], 54)
    rh = hint('Берём прядку и катаем волоски между пальцами', emo='👌')
    bt = [band(None, 'ТОНКИЕ', right=1, icon='thin'), band(None, 'СРЕДНИЕ', right=2, icon='mid'),
          band(None, 'ПЛОТНЫЕ', right=3, icon='thick')]
    stud, subke, course = brand('students', 'cream'), brand('sub_ke', 'ink'), brand('course', 'cream')
    ok = lambda tt: talkish(m, tt)
    fin_name = dark_bar([('Катя Стриж', 'white')], 84, padx=44)

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        pi, po, v = life(t, 0, or1[1] - .05, .35, .25)
        if v:
            blit(fr, bad, 60, TOPY, 1 - po, cliph=bad.shape[0] * eo3(pi))
        slide_in(fr, bad2, 60, TOPY + bad.shape[0] + 16, t, 1.6, or1[1] - .05, frm='up')
        slide_in(fr, good, 60, TOPY - 20, t, end[0], end[1] - .1, frm='pop')
        if end[0] <= t < f0:
            subs(fr, t, m, y=SUBY, ok=ok)
        slide_in(fr, q, 60, TOPY, t, hook[0] + .05, why[1] - .2, frm='wipe')
        slide_in(fr, stud, 60, LOWY - 30, t, why[0] + .1, take[1] - .1, frm='left')
        slide_in(fr, rh, 60, 180, t, roll[0] + .1, roll[1] - .15, frm='up')
        for spr, (a, b) in zip(bt, [(thin[0], thin2[1]), (mid[0], mid[1]), (thick[0], thick[1])]):
            pi, po, v = life(t, a + .05, b - .1, .4, .3)
            if v:
                blit(fr, spr, 0, 170, clipw=max(1, W * (eo3(pi) if po == 0 else 1 - ei3(po))))
        slide_in(fr, subke, 60, LOWY - 30, t, mid[0] + .3, mid[1] - .2, frm='left')
        if t >= f0:
            p = eo3(prog(t, f0 + .1, .45))
            blit(fr, fin_name, W / 2 - fin_name.shape[1] / 2, 640 + 40 * (1 - p), p)
            slide_in(fr, course, (W - course.shape[1]) / 2, 830, t, f0 + .45, 99, frm='up')
        return fr

    ev = [(0, 'whoosh'), (1.6, 'pop'), (end[0], 'ding'), (hook[0], 'swish'), (why[0] + .1, 'pop'), (roll[0], 'swish')] + \
         [(x, 'whoosh') for x in (thin[0], mid[0], thick[0])] + [(mid[0] + .3, 'pop'), (f0, 'whoosh'), (f0 + .45, 'ding')]
    return m, fn, ev, dict(speed=1.05, grade='cool')


V = dict(g1a=g1a, g1b=g1b, g1c=g1c, g2a=g2a, g2b=g2b, g2c=g2c)

if __name__ == '__main__':
    mode = sys.argv[1]
    for k in sys.argv[2:]:
        m, fn, ev, opt = V[k]()
        if mode == 'sheet':
            ts = list(np.arange(.3, m.dur, max(.9, m.dur / 30)))
            sheet2(k, fn, ts, G2 + f'sheet_{k}.jpg', scale=.2, per=8)
            print('sheet', k, len(ts))
        else:
            out = G2 + f'out/{k}.mp4'
            n = run2(k, fn, ev, out, **opt)
            print('render', k, n)
