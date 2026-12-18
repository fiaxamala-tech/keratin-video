# Группы 3 (6187 «моя формула на тонкие») и 4 (6189 «правило 10 %») — 18.12. Хуки по «Хуки — правила v3».
import sys
sys.path.insert(0, '/home/claude/g2')
from vers2 import *   # cover, cover_show, intro, consult, endcard_show, divider, seq, final_dim, band, hint, chat, qcard, cheat...


@functools.lru_cache(None)
def mini_intro():
    w, h = 470, 128
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 28), rgb(x, 'ink', .9), x.fill()))
    c.text('Катя Стриж', 26, 16, 42, 'Black', color=C['white'])
    c.text('технолог · опыт 13+ лет', 28, 74, 28, 'Bold', color=C['aqual'])
    return c.a


@functools.lru_cache(None)
def band2(num, title, sub, style='ink'):
    """лента на стыке сплита в 2 строки"""
    H2 = 150
    c = Canvas(W, H2)
    if style == 'ink':
        c.cairo(lambda x: (rgb(x, 'ink', .95), x.rectangle(0, 0, W, H2), x.fill(), cgrad(x, 0, 0, W, 6), x.rectangle(0, 0, W, 6), x.fill(),
                           cgrad(x, 0, H2 - 6, W, 6), x.rectangle(0, H2 - 6, W, 6), x.fill()))
        tc, sc = C['white'], C['aqual']
    else:
        c.cairo(lambda x: (rgb(x, 'cream', .97), x.rectangle(0, 0, W, H2), x.fill(), cgrad(x, 0, 0, 16, H2), x.rectangle(0, 0, 16, H2), x.fill()))
        tc, sc = C['ink'], C['deep']
    xx = 40
    if num:
        T_ = 96
        c.cairo(lambda x: (rr(x, xx, (H2 - T_) / 2, T_, T_, 24), cgrad(x, xx, 0, T_, H2), x.fill()))
        mm = tmask(num, 50, 'Black'); c.mask(mm, xx + (T_ - mm.shape[1]) / 2, (H2 - mm.shape[0]) / 2 - 2, color=C['white'])
        xx += T_ + 28
    size = 54
    while twidth(title, size, 'Black') > W - xx - 40 and size > 32:
        size -= 2
    c.text(title, xx, 18, size, 'Black', color=tc, sp=1)
    s2 = 32
    while twidth(sub, s2, 'Bold') > W - xx - 40 and s2 > 22:
        s2 -= 1
    c.text(sub, xx + 2, 88, s2, 'Bold', color=sc)
    return c.a


def band2_show(fr, spr, t, t0, t1, y=883):
    pi, po, v = life(t, t0, t1, .35, .25)
    if not v:
        return
    cw = W * (eo3(pi) if po == 0 else 1 - ei3(po))
    blit(fr, spr, 0, y, clipw=max(1, cw))


@functools.lru_cache(None)
def digit_card(total, result, w=960):
    """«36 г» → последняя цифра закрывается → «= 3 г активатора» (рисуется по кадрам через p)"""
    return None


def digit_show(fr, t, t0, t1, total, result, y=330, x=60):
    """инфографика правила 10 %: число состава, последняя цифра закрывается зелёной плашкой"""
    pi, po, v = life(t, t0, t1, .35, .3)
    if not v:
        return
    a = (1 - po) * clamp(pi * 2)
    w, h = 960, 270
    c = Canvas(w, h)
    c.cairo(lambda q: (rr(q, 0, 0, w, h, 36), rgb(q, 'white', .96), q.fill()))
    c.text('состав', 40, 22, 30, 'Bold', color=C['muted'])
    s = 150
    tw = twidth(total, s, 'Black')
    c.text(total, 40, 52, s, 'Black', color=C['ink'])
    c.text('г', 40 + tw + 10, 120, 60, 'Black', color=C['ink'])
    blit(fr, c.a, x, y + 30 * (1 - eo3(pi)), a)
    # закрываем последнюю цифру
    pc = eo3(prog(t, t0 + .6, .35))
    lw = twidth(total[-1], s, 'Black')
    if pc > 0:
        cover_ = Canvas(int(lw + 24), 170)
        cover_.cairo(lambda q: (rr(q, 0, 0, lw + 24, 170, 26), cgrad(q, 0, 0, lw + 24, 170), q.fill()))
        blit(fr, cover_.a, x + 40 + tw - lw - 12, y + 50 - 150 * (1 - pc), a * pc)
    pr = eback(prog(t, t0 + 1.1, .4), 1.6)
    if pr > 0:
        r = Canvas(380, 200)
        r.cairo(lambda q: (rr(q, 0, 0, 380, 200, 32), rgb(q, 'ink', .94), q.fill()))
        r.text('= ' + result + ' г', 30, 20, 96, 'Black', img='grad')
        r.text('активатора · 10 %', 32, 138, 30, 'Bold', color=C['white'])
        blit(fr, r.a, x + 560 + 190, y + 135, a, max(.01, pr), anchor=(.5, .5))


# =====================================================================
def g3(ver):
    m = Meta2(ver)
    v = ver[-1]
    it, pl, gl, ai = m.T('intro'), m.T('plast'), m.T('gloss'), m.T('aid')
    f0, e0 = m.T('final')[0], m.T('endcard')[0]
    names = [('ПЛАСТИКА', 'питание · восстановление · комфорт в работе'), ('EXTRA GLOSS', 'термозащита и блеск'),
             ('KERATIN AID', 'меньше запаха и дыма')]
    segs = [pl, gl, ai]
    cov = {'a': cover(((('Моя формула', 'white'),), (('на тонкие', 'white'),), (('кудри', 'ink'),))),
           'b': cover(((('Тонкие вьются?', 'white'),), (('Смешиваю так', 'ink'),))),
           'c': cover(((('Что я добавляю', 'white'),), (('тонким волосам', 'ink'),)))}[v]
    style = {'a': 'ink', 'b': 'cream', 'c': 'ink'}[v]
    bands = [band2(str(i + 1) if v != 'b' else None, n, s, style) for i, (n, s) in enumerate(names)]
    jk = brand('jk', 'cream')
    cheatd = cheat('МОЯ ФОРМУЛА', 'тонкие волосы со средним завитком · Катя Стриж',
                   (('1', 'Пластика', 'питание, восстановление и комфорт в работе'), ('2', 'Extra Gloss', 'термозащита и блеск'),
                    ('3', 'Keratin Aid', 'снижает запах и дым'))) if v == 'a' else None
    fin_name = dark_bar([('Катя Стриж', 'white')], 84, padx=44)
    steps = [(str(i + 1), s[0], s[1]) for i, s in enumerate(segs)]

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        if t < f0:
            divider(fr)
        cover_show(fr, cov, t, max(3.0, it[1] - .1), y=960 - cov.shape[0] / 2)
        slide_in(fr, mini_intro(), W - 470 - 30, 40, t, 3.1, pl[1] - .2, frm='pop')
        for i, (a, b) in enumerate(segs):
            band2_show(fr, bands[i], t, a, b - .03)
        if f0 <= t < e0:
            if cheatd:
                cheat_show(fr, t, f0, cheatd[0], cheatd[1], top=230)
                slide_in(fr, jk, (W - jk.shape[1]) / 2, 1400, t, f0 + .9, e0 + .2, frm='up')
            else:
                p = eo3(prog(t, f0 + .1, .45))
                blit(fr, fin_name, W / 2 - fin_name.shape[1] / 2, 480 + 40 * (1 - p), p)
                lab = dark_bar([('Все составы Jkeratin — у нас', 'white')], 40, padx=30)
                blit(fr, lab, W / 2 - lab.shape[1] / 2, 650 + 40 * (1 - p), p)
                slide_in(fr, jk, (W - jk.shape[1]) / 2, 780, t, f0 + .3, e0 + .2, frm='up')
                if v == 'b':
                    slide_in(fr, consult(), 60, 950, t, f0 + .6, e0 + .2, frm='up')
                else:
                    slide_in(fr, order_pill(), (W - 430) / 2, 950, t, f0 + .6, e0 + .2, frm='pop')
                    c_ = brand('course', 'cream')
                    slide_in(fr, c_, (W - c_.shape[1]) / 2, 1070, t, f0 + .9, e0 + .2, frm='up')
        return endcard_show(fr, t, e0)

    ev = [(3.1, 'pop')] + [(s[0], 'whoosh') for s in segs] + [(f0, 'whoosh'), (f0 + .7, 'ding'), (e0, 'swish')]
    opt = dict(a=dict(speed=1.0, grade='fresh'), b=dict(speed=1.03, grade='warm'), c=dict(speed=1.02, grade='cool'))[v]
    return m, fn, ev, opt


# =====================================================================
def g4(ver):
    m = Meta2(ver)
    v = ver[-1]
    T_ = m.T
    tags = [c['tag'] for c in m.clips]
    f0, e0 = T_('final')[0], T_('endcard')[0]
    r36, r40, rule, mass, sure, gold = T_('r36'), T_('r40'), T_('rule'), T_('mass'), T_('sure'), T_('gold')
    DZ4 = 330
    cov = {'a': cover(((('10 % —', 'white'),), (('формула', 'white'),), (('без ошибок', 'ink'),))),
           'b': cover(((('Сколько класть', 'white'),), (('активатора?', 'white'),), (('Закрой цифру', 'ink'),))),
           'c': cover(((('Мастера до сих пор', 'white'),), (('считают', 'white'),), (('активатор?', 'ink'),)))}[v]
    cov_end = 3.0
    jk = brand('jk', 'cream')
    bands = {'gold': band(None, '10 % — ЗОЛОТАЯ ФОРМУЛА'), 'r36': band('01', '36 Г СОСТАВА → 3 Г'), 'r40': band('02', '40 Г СОСТАВА → 4 Г'),
             'aid': band(None, 'KERATIN AID — МЕНЬШЕ ЗАПАХА'), 'rule': band(None, 'ЗАКРОЙ ПОСЛЕДНЮЮ ЦИФРУ'),
             'mass': band(None, '10 % ОТ МАССЫ'), 'sure': band(None, 'НИ ОДНОЙ ОШИБКИ')}
    items = []
    chs = None
    if v == 'a':
        items = [(cov_end + .1, r36[0] - .1, intro())]
    elif v == 'b':
        items = [(cov_end + .1, rule[1] - .1, intro())]
        chs = [(r36[0] + .3, 'Закрой последнюю цифру веса состава — это и есть 10 %', 'r', 'Катя Стриж'),
               (mass[0] + .1, 'Работает с любым активатором', 'r', 'Катя Стриж')]
    else:
        items = []
    if v != 'c':
        items += [(sure[0] + .1, sure[1] - .1, brand('sub_katya' if v == 'a' else 'sub_ke', 'ink'))]
    else:
        items += [(rule[0] + .1, rule[0] + 3.3, intro()), (rule[0] + 3.5, rule[1] - .1, hint('Закрываешь одну цифру — и доза готова', emo='☝️')),
                  (mass[0] + .05, sure[1] - .1, brand('students', 'cream'))]
    fin_name = dark_bar([('Катя Стриж', 'white')], 84, padx=44)
    cheatd = cheat('ПРАВИЛО 10 %', 'активатор без ошибок · Катя Стриж',
                   (('1', 'Вес состава', 'например, 36 г или 40 г'), ('2', 'Закрой последнюю цифру', '36 → 3 · 40 → 4'),
                    ('3', 'Это граммы активатора', '10 % от массы — с любым активатором'))) if v == 'a' else None

    def fn(t, fr):
        fr = final_dim(fr, t, f0, .5)
        if t < f0:
            divider(fr)
        cover_show(fr, cov, t, cov_end)
        for k, spr in bands.items():
            if k in tags:
                a, b = T_(k)
                if t >= max(a, cov_end + .3) - .01:
                    band_show(fr, spr, t, max(a, cov_end + .3), b - .03)
        # инфографика «закрой цифру» — в верхней половине на торсе (не на лице и не на руках)
        if t >= cov_end:
            digit_show(fr, t, max(r36[0], cov_end) + .2, r36[1] - .1, '36', '3', y=620)
            digit_show(fr, t, r40[0] + .2, r40[1] - .1, '40', '4', y=620)
        seq(fr, t, items, y=620)
        if chs:
            chat(fr, t, [c for c in chs], bottom=890, until=sure[0] - .15, typing_d=.35) if not (r36[0] <= t < r36[1] or r40[0] <= t < r40[1]) else None
        if f0 <= t < e0:
            if cheatd:
                cheat_show(fr, t, f0, cheatd[0], cheatd[1], top=230)
                slide_in(fr, jk, (W - jk.shape[1]) / 2, 1400, t, f0 + .9, e0 + .2, frm='up')
            else:
                p = eo3(prog(t, f0 + .1, .45))
                blit(fr, fin_name, W / 2 - fin_name.shape[1] / 2, 520 + 40 * (1 - p), p)
                slide_in(fr, jk, (W - jk.shape[1]) / 2, 700, t, f0 + .3, e0 + .2, frm='up')
                if v == 'b':
                    slide_in(fr, consult(), 60, 870, t, f0 + .6, e0 + .2, frm='up')
                else:
                    slide_in(fr, order_pill(), (W - 430) / 2, 870, t, f0 + .6, e0 + .2, frm='pop')
                    c_ = brand('course', 'cream')
                    slide_in(fr, c_, (W - c_.shape[1]) / 2, 990, t, f0 + .9, e0 + .2, frm='up')
        return endcard_show(fr, t, e0)

    ev = [(max(r36[0], 3.0) + .8, 'tick'), (max(r36[0], 3.0) + 1.3, 'pop'), (r40[0] + .8, 'tick'), (r40[0] + 1.3, 'pop'),
          (f0, 'whoosh'), (f0 + .7, 'ding'), (e0, 'swish')]
    if chs:
        ev += [(c[0], 'blip') for c in chs]
    opt = dict(a=dict(speed=1.02, grade='neutral'), b=dict(speed=1.05, grade='fresh'), c=dict(speed=1.0, grade='warm'))[v]
    return m, fn, ev, opt


V3 = {k: (lambda k=k: (g3 if k.startswith('g3') else g4)(k)) for k in ['g3a', 'g3b', 'g3c', 'g4a', 'g4b', 'g4c']}

if __name__ == '__main__':
    mode = sys.argv[1]
    for k in sys.argv[2:]:
        m, fn, ev, opt = V3[k]()
        if mode == 'sheet':
            ts = [0.0, 1.5] + list(np.arange(3.0, m.dur, max(1.0, m.dur / 22))) + [m.dur - 1.0]
            sheet2(k, fn, ts, G2 + f'sheet3_{k}.jpg', scale=.2, per=8)
            print('sheet', k, len(ts))
        else:
            n = run2(k, fn, ev, G2 + f'out/{k}.mp4', **opt)
            print('render', k, n, flush=True)
