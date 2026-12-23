# Оформление v12 (Катя 23.12, вечер):
#  • СВЕРХУ — речь Кати текстом: A — субтитры фразами + шкала шагов + шпаргалка; B — переписка; C — крупные субтитры по словам + «ИТОГ»
#    (миф/правда в C — только там, где миф реально есть: sp['myth_real']);
#  • СНИЗУ — смыслы: новый примерно каждые 7 с, держится 3–4 с (успеть прочитать):
#    «Катя Стриж — технолог-преподаватель с 2013 года» / «обучаю кератину с 2013 года» (чередуем) + через 3 с кнопка «Подпишись» на 1,5 с;
#    «Любимый бренд Jkeratin — заказывай у нас» + «ссылка в шапке профиля»; курсы (по теме ролика); «Jkeratin дешевле, чем на Wildberries»;
#  • в конце — Keratin.Expert, «Бесплатная доставка по всей России».
import sys, os, json, re, functools
sys.path.insert(0, '/home/claude/g2')
from vers11 import *          # noqa: SP, GRADE, endcard2 и инструменты kit/vers7
import vers11

LOWY = 1490                   # верх нижней плашки (нижняя картинка, под руками; кнопка — под плашкой)
SUBY = 760                    # центр субтитров сверху (на платье, под лицом)

# ---------- смыслы для нижней картинки ----------
M = {
    'intro1': ('plus', 'Катя Стриж', 'технолог-преподаватель с 2013 года', 'ink', 'sub'),
    'intro2': ('plus', 'Катя Стриж', 'обучаю кератину с 2013 года', 'ink', 'sub'),
    'jk': ('💚', 'Любимый бренд Jkeratin', 'заказывай у нас по выгодным ценам', 'cream', 'link'),
    'courses': ('🎓', 'Хочешь стать экспертом, как я?', 'онлайн-курсы 500–2000 ₽ · ссылка в шапке', 'cream', None),
    'wbl': ('🛍️', 'Мы есть на Wildberries', 'ссылка на наш Wildberries — в шапке профиля', 'cream', None),
    'jk_cheap': ('💚', 'Любимый бренд Jkeratin', 'у нас дешевле — заказывай', 'cream', 'link'),
    'sub_useful': ('plus', 'Keratin.Expert, подписывайся', 'у нас полезно', 'ink', None),
    'sub_end': ('plus', 'Keratin.Expert, подпишись', '@keratin.expert · разбираем технику каждый день', 'ink', None),
    'speed': ('⚡', 'Курс «Скорость» — 2000 ₽', 'делай кератин быстро и качественно', 'ink', 'link'),
    'blond': ('🎓', 'Курс «Кератин на блонд»', '1000 ₽ · онлайн', 'ink', 'link'),
    'curly': ('🎓', 'Курс «Кератин на сильно вьющиеся»', '1000 ₽ · онлайн', 'ink', 'link'),
    'recon_edu': ('🎓', 'Онлайн-обучение реконструкции', '500 ₽ · ссылка в шапке профиля', 'ink', None),
    'recon': ('🎓', 'Реконструкция — обучение 500 ₽', 'или закажи состав у нас — дадим инструкцию', 'ink', 'link'),
    'recon_order': ('🛒', 'Или закажи состав у нас', 'опытным мастерам дадим инструкцию', 'cream', 'link'),
    'free': ('🚚', 'Бесплатная доставка по России', 'заказывай Jkeratin у нас', 'cream', 'link'),
    'share': ('📩', 'Отправь тому,', 'кому это интересно', 'cream', None),
}


@functools.lru_cache(None)
def mean_spr(k):
    icon, l1, l2, style, _ = M[k]
    key = 'm12_' + k
    BRAND[key] = (icon, l1, l2)
    return brand(key, style, maxw=1000)


@functools.lru_cache(None)
def extra_spr(kind):
    txt, size = ('+ ПОДПИШИСЬ', 34) if kind == 'sub' else ('ССЫЛКА В ШАПКЕ ПРОФИЛЯ', 30)
    return pill(int(twidth(txt, size, 'Black', 2) + 90), 74, txt, size, 'Black', sp=2)


PRIO = {'intro1': 0, 'intro2': 0, 'jk': 1, 'jk_cheap': 1, 'wbl': 2.5, 'speed': 2, 'blond': 2, 'curly': 2, 'recon_edu': 2, 'recon_order': 2, 'recon': 1.2,
        'free': 4, 'courses': 5, 'share': 6}


def low_plan(keys, t_start, t_end, step=7.0, show=3.8, min_step=5.0, must=()):
    """расписание нижних смыслов: каждые ~7 с; в коротком ролике шаг сжимается до 5 с,
    а если всё равно не помещается — отпадают менее важные (WB, доставка, общие курсы), порядок сохраняется"""
    n_fit = max(1, int((t_end - 3.0 - t_start) // min_step) + 1)
    if len(keys) > n_fit:
        keep = sorted(range(len(keys)), key=lambda i: (.5 if keys[i] in must else PRIO[keys[i]], i))[:n_fit]
        keys = [keys[i] for i in sorted(keep)]
    n = len(keys)
    if n > 1:
        step = max(min_step, min(step, (t_end - show - t_start) / (n - 1)))
    out = []
    for i, k in enumerate(keys):
        a = t_start + i * step
        d = 4.5 if M[k][4] == 'sub' else (4.2 if M[k][4] else show)
        if a + 2.8 > t_end:
            break
        out.append((a, min(a + d, t_end), k))
    return out


def low_show(fr, t, plan):
    for a, b, k in plan:
        if a - .05 <= t < b + .35:
            spr = mean_spr(k)
            slide_in(fr, spr, 40, LOWY, t, a, b, frm='left')
            ex = M[k][4]
            if ex:
                ea = a + (3.0 if ex == 'sub' else 2.0)
                eb = min(b, ea + (1.5 if ex == 'sub' else 2.2))
                if ea <= t < eb + .3:
                    slide_in(fr, extra_spr(ex), 52, LOWY + spr.shape[0] + 12, t, ea, eb, d=.3, frm='pop')
            return


# ---------- субтитры речи ----------
FIX = [(r'J\s*-?\s*кератин\w*|Джей\s*-?\s*кератин\w*|Jkeratin\w*', 'Jkeratin'), (r'\bShine\b|\bШайн\w*', 'Shine'),
       (r'\bАфро\b', 'Afro'), (r'\bФикс\b', 'Fix'), (r'Keratin A\b|Кератин Эйд\w*|Keratin Aid', 'Keratin Aid'),
       (r'Экстра\s*Глосс\w*|Extra\s*Gloss', 'Extra Gloss'), (r'Хэйр\s*Репэйр|Hair\s*Repair', 'Hair Repair'),
       (r'S\s*плюс\s*S|S\s*\+\s*S|эс\s*плюс\s*эс', 'S+S'), (r'упрямлени', 'выпрямлени'), (r'кератинного', 'кератинового'),
       (r'\bпластик(у|а|ой|и)\b', r'Пластик\1'), (r'\bсчёсываю', 'счёсываю'), (r'Keratin\.?\s*Expert', 'Keratin.Expert'), (r'(\w) -(\w)', r'\1-\2'), (r'(\d)-(\d)', r'\1–\2'),
       (r'S\s*\+\s*,?\s*S', 'S+S')]


def load_words(g, fixes=()):
    import difflib
    ws = json.load(open(G2 + f'demo/sub_{g}.json'))
    src = [w['w'] for w in ws]
    txt = ' '.join(src)
    for a, b in list(FIX) + list(fixes):
        txt = re.sub(a, b, txt)
    toks = txt.split()
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, src, toks, autojunk=False).get_opcodes():
        if op == 'equal':
            out += [dict(w=toks[j1 + k], s=ws[i1 + k]['s'], e=ws[i1 + k]['e']) for k in range(i2 - i1)]
        elif j2 > j1:            # заменённые слова — по времени исходного куска
            s0 = ws[i1]['s'] if i2 > i1 else (ws[i1 - 1]['e'] if i1 else 0)
            e0 = ws[i2 - 1]['e'] if i2 > i1 else s0 + .2
            n = j2 - j1
            out += [dict(w=toks[j1 + k], s=round(s0 + (e0 - s0) * k / n, 2), e=round(s0 + (e0 - s0) * (k + 1) / n, 2)) for k in range(n)]
    return out


def phrases(ws, maxc=46):
    out, cur = [], []
    for i, w in enumerate(ws):
        cur.append(w)
        txt = ' '.join(x['w'] for x in cur)
        nxt = ws[i + 1] if i + 1 < len(ws) else None
        gap = (nxt['s'] - w['e']) if nxt else 9
        if re.search(r'[.?!]$', w['w']) or len(txt) >= maxc or gap > .45 or (re.search(r',$', w['w']) and len(txt) > 24):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


@functools.lru_cache(None)
def phrase_spr(txt, size=50):
    lines = wrap(txt, size, 'ExtraBold', 900)
    lh = size * 1.22
    w = int(max(twidth(l, size, 'ExtraBold') for l in lines) + 56)
    h = int(lh * len(lines) + 34)
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 26), rgb(x, 'ink', .78), x.fill()))
    for i, l in enumerate(lines):
        c.text(l, (w - twidth(l, size, 'ExtraBold')) / 2, 15 + i * lh, size, 'ExtraBold', color=C['white'])
    return c.a


def phrase_show(fr, t, phs):
    for ph in phs:
        a, b = ph[0]['s'] - .05, ph[-1]['e'] + .2
        if a <= t < b:
            spr = phrase_spr(' '.join(w['w'] for w in ph))
            p = eo3(prog(t, a, .15))
            blit(fr, spr, W / 2, SUBY + 14 * (1 - p), p, anchor=(.5, .5))
            return


def karaoke_show(fr, t, chs):
    for ch in chs:
        a, b = ch[0]['s'] - .03, ch[-1]['e'] + .12
        if a <= t < b:
            act = 0
            for i, w in enumerate(ch):
                if t >= w['s'] - .03:
                    act = i
            sp = sub_spr(tuple(w['w'] for w in ch), act, size=78)
            p = eback(prog(t, a, .18), 2.)
            blit(fr, sp, W / 2, SUBY, 1, max(.01, lerp(.8, 1, p)), anchor=(.5, .5))
            return


@functools.lru_cache(None)
def itog_spr(txt, w=960):
    size = 60
    lines = wrap(txt, size, 'Black', w - 90)
    lh = size * 1.18
    h = int(150 + lh * len(lines) + 40)
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 40), rgb(x, 'cream', .97), x.fill()))
    c.over(pill(230, 74, 'ИТОГ', 40, 'Black', sp=3), 45, 40)
    for i, l in enumerate(lines):
        c.text(l, 45, 140 + i * lh, size, 'Black', color=C['ink'])
    return c.a


def gen12(ver):
    key, v = ver[:-1], ver[-1]
    sp = SP[key]
    m = Meta2('n' + ver)
    tags = [c['tag'] for c in m.clips]
    S = [c for c in m.clips if c['tag'] != 'tail'][-1]['t1']      # конец речи
    tail0, e0, cov_end = S, m.dur - 1.6, 3.0
    cov = cover(sp['cov'][v], w=1040, size=118)
    ws = load_words(key, sp.get('subfix', ()))
    ws = [w for w in ws if w['s'] < S - .05]
    gi = int(re.sub(r'\D', '', key))
    intro_k = 'intro1' if (gi + 'abc'.index(v)) % 2 == 0 else 'intro2'      # чередуем формулировку
    plan = low_plan([intro_k] + sp['mean'], cov_end + .25, S - .1, must=sp.get('must', ()))   # в финале — «подпишись»
    plan_keys = [k for _, _, k in plan]

    phs = chs_k = chs = steps = None
    if v == 'a':
        phs = phrases(ws)
        bands = [x for x in sp['bands'] if x[0] in tags and m.T(x[0])[1] - max(m.T(x[0])[0], cov_end + .3) > .6]
        bands.sort(key=lambda x: m.T(x[0])[0])
        steps = [(str(i + 1), max(m.T(tg)[0], cov_end + .3), m.T(tg)[1]) for i, (tg, _, _) in enumerate(bands)] or None
    elif v == 'b':
        raw = []
        for tg, off, txt, side, who in sp['chat']:
            if tg == '_q':
                t0 = cov_end + .06
            elif tg in tags:
                a, b = m.T(tg); t0 = max(min(a + off, b - .4), cov_end + .1)
            else:
                continue
            raw.append([t0, txt, side, who])
        raw.sort(key=lambda x: x[0])
        for i in range(1, len(raw)):
            raw[i][0] = max(raw[i][0], raw[i - 1][0] + 1.7)
        chs = [tuple(c) for c in raw if c[0] < S - .6]
    else:
        chs_k = chunks(ws, maxc=18, maxw=3)

    cheatd = cheat(*sp['cheat']) if v == 'a' else None
    tail_spr = None
    if v == 'c':
        mr = sp.get('myth_real')
        if mr:
            my, segs = verdict('myth', mr[0], size=50)
            tr_, _ = verdict('truth', mr[1], size=50)
            tail_spr = ('myth', my, segs, tr_)
        else:
            tail_spr = ('itog', itog_spr(sp['itog']))

    def fn(t, fr):
        if t < tail0:
            if m.kind(t) not in ('full', 'fullbt'):
                divider(fr)
            if t >= cov_end + .1:
                if phs:
                    phrase_show(fr, t, phs)
                if chs_k:
                    karaoke_show(fr, t, chs_k)
        else:
            fr = final_dim(fr, t, tail0, .45)
        if t < tail0:
            low_show(fr, t, plan)
        if steps:
            al = clamp(prog(t, steps[0][1] - .1, .35)) * (1 - clamp(prog(t, S - .3, .3)))
            progress(fr, t, steps, al, y=40, label='ШАГ', lab_y=62)
        if chs:
            chat(fr, t, chs, bottom=945, until=S - .1, typing_d=.4)
        if cheatd and tail0 <= t < e0:
            cheat_show(fr, t, tail0, cheatd[0], cheatd[1], top=330)
        if tail0 <= t < e0:
            slide_in(fr, mean_spr(sp.get('end', 'sub_end')), 40, LOWY, t, tail0 + .25, e0, frm='left')   # с G18 через раз «подписывайся, у нас полезно»
            if 'wbl' not in plan_keys:
                slide_in(fr, mean_spr('wbl'), 40, LOWY - 150, t, tail0 + .45, e0, frm='left')
        if tail_spr and tail0 <= t < e0:
            if tail_spr[0] == 'itog':
                slide_in(fr, tail_spr[1], 60, 520, t, tail0 + .05, e0, frm='up')
            else:
                _, my, segs, tr_ = tail_spr
                mid = tail0 + (e0 - tail0) * .45
                slide_in(fr, my, 60, 520, t, tail0 + .05, e0, frm='up')
                strike(fr, 60, 520, segs, eo3(prog(t, tail0 + .5, .5)))
                slide_in(fr, tr_, 60, 520 + my.shape[0] + 30, t, mid, e0, frm='up')
        if t < cov_end + .3:
            a = .42 * (1 - clamp(prog(t, cov_end, .3)))
            if a > 0:
                cv2.convertScaleAbs(fr, dst=fr, alpha=1 - a)
            cover_show(fr, cov, t, cov_end)
        return endcard2_show(fr, t, e0)

    ev = [(cov_end + .15, 'pop'), (e0, 'swish'), (tail0 + .3, 'whoosh')] + [(a + .05, 'whoosh') for a, b, k in plan]
    ev += [(a + (3.0 if M[k][4] == 'sub' else 2.0), 'blip') for a, b, k in plan if M[k][4]]
    if chs:
        ev += [(c[0], 'blip') for c in chs]
    if cheatd or tail_spr:
        ev.append((tail0 + .1, 'ding'))
    g, sp_ = GRADE[v]
    return m, fn, ev, dict(speed=sp_, grade=g), plan


# финальная заставка: доставка бесплатная (Катя 23.12)
@functools.lru_cache(None)
def endcard3():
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
    line('Бесплатная доставка по всей России', 1190, 42, 'ink', 'ExtraBold')
    return c.a


def endcard2_show(fr, t, e0):
    if t < e0:
        return fr
    p = eo3(prog(t, e0, .18))
    blit(fr, endcard3(), W / 2, H / 2, p, 1.04 - .04 * p, anchor=(.5, .5))
    return fr


# смыслы снизу, ИТОГ и настоящие мифы (Катя 23.12) — по группам
EX12 = {
    'g5': dict(mean=['jk', 'curly', 'wbl'], itog='Шляпная зона — отступ от бугорков, остальное 1–1,5 см. Пушок по краю — отдельно',
               myth_real=('Отступили от корней — пушок по краю не трогаем', 'Пушок по краю прорабатываем отдельно: состав + утюжок'),
               cov={'a': L([('Объём у корней?', w_)], [('Отступай', i_)], [('от бугорков', i_)]),
                    'b': L([('Сохранить объём?', w_)], [('Нащупай бугорки', i_)]),
                    'c': L([('Пушок по краю —', w_)], [('не пропускай', i_)])}),
    'g6': dict(subfix=[(r'нано-?\s*-?[Пп]ластика', 'нанопластика'), (r'осветления или химическая', 'осветления, химическая')], mean=['jk', 'recon', 'blond', 'wbl'], itog='Было осветление — другая температура, S+S и реконструкция',
               cov={'a': L([('Осветлённые', w_)], [('волосы?', w_)], [('Меняй 3 вещи', i_)]),
                    'b': L([('Блонд на кератин?', w_)], [('Сначала', i_)], [('спроси это', i_)]),
                    'c': L([('Блонд + кератин', w_)], [('= S+S и', i_)], [('реконструкция', i_)])}),
    'g7': dict(subfix=[(r'надолго и комфорт', 'надолго или комфорт')], mean=['jk', 'wbl', 'courses'], itog='Клиентке важен комфорт — Пластика Jkeratin: выпрямит тонкие волосы',
               cov={'a': L([('Сильный эффект', w_)], [('или комфорт?', w_)], [('Выбери состав', i_)]),
                    'b': L([('Тонкие волосы?', w_)], [('Подойдёт', i_)], [('любой состав', i_)]),
                    'c': L([('Тонкие волосы:', w_)], [('беру Пластику', i_)], [('Jkeratin', i_)])}),
    'g8': dict(mean=['jk', 'blond', 'wbl', 'courses'],
               itog='Тонкие волосы — любой состав. Самый комфортный — Пластика Jkeratin: до 5 месяцев'),
    'g9': dict(mean=['jk_cheap', 'wbl', 'courses'], itog='Можно и без активатора. С ним клиентке приятно, а себестоимость та же',
               myth_real=('Активаторы делают процедуру дороже', 'Себестоимость не растёт, а клиенты это любят')),
    'g10': dict(mean=['jk', 'wbl', 'courses'], subfix=[(r'Активаторы, которые', 'Активатор, который')], itog='Extra Gloss — во все составы, кроме Shine. Keratin Aid снижает запах'),
    'g11': dict(mean=['jk', 'recon', 'blond', 'wbl'], subfix=[(r'Активаторы S\+S', 'Активатор S+S')],
                itog='Осветление или химзавивка: S+S + реконструкция Hair Repair. Ломкость уходит за 3 процедуры'),
    'g12': dict(mean=['jk', 'wbl', 'courses'], subfix=[(r'не (окрашенных|осветленных|поврежденных)', r'не\1')], itog='Отступ 2–3 см от корней, в шляпной зоне — выше бугров',
                myth_real=('Кератин наносим от самых корней', 'Отступаем 2–3 см — сохраняем естественный объём')),
    'g13': dict(mean=['jk', 'blond', 'curly', 'wbl'],
                itog='Запах зависит от силы состава и от волос: пористые и густые пахнут сильнее'),
    'g14': dict(mean=['jk_cheap', 'curly', 'wbl', 'courses'], itog='Одна закрутка, вверх и зажим к корням — иначе корни не проработать'),
    'g15': dict(mean=['jk', 'speed', 'wbl', 'blond'], subfix=[(r'широких не делая', 'широких, не делая')], itog='Негустые волосы: затылок на 3 широкие пряди — работаю очень быстро',
                myth_real=('Кератин — только тонкими прядками', 'Негустые волосы — затылок на 3 широкие пряди')),
    'g16': dict(mean=['jk', 'speed', 'wbl'], must=['speed'], subfix=[(r'не густые или', 'не густые, или')], itog='Виски — пополам или на 3 пряди: быстрее и без потери качества'),
    'g17': dict(mean=['jk', 'speed', 'wbl', 'blond'], subfix=[(r'Так нанести кератин очень быстро\.', 'Как нанести кератин очень быстро?')], itog='Много состава сразу и счёсываю излишки — 5–10 минут на любые волосы',
                myth_real=('Наносить тонкими прядками по чуть-чуть', 'Много состава сразу + счёсываю излишки = 5–10 минут')),
}
for _k, _v in EX12.items():
    SP[_k].update(_v)


# ---------- G18–G20 (монтаж 23.12) ----------
_K = 'Катя Стриж'
SP.update({
    'g18': dict(
        cov={'a': L([('Клиенты платят', w_)], [('за результат', i_)]),
             'b': L([('Быстрый кератин', w_)], [('= плохой', i_)], [('сервис?', i_)]),
             'c': L([('Быстрее —', w_)], [('больше клиентов', w_)], [('и денег', i_)])},
        bands=[('how', 'ЗАЧЕМ БЫСТРЕЕ', 'почему я рекомендую ускоряться'), ('talk', '«А КАК ЖЕ СЕРВИС?»', 'за что тогда платит клиент'),
               ('pay', 'ЗА РЕЗУЛЬТАТ', 'клиент ценит своё время'), ('more', 'ВАША ВЫГОДА', 'больше клиентов, денег и отдыха')],
        cheat=('ЗАЧЕМ УСКОРЯТЬСЯ', _K, (('1', 'Клиент', 'платит за результат'), ('2', 'Вы', 'берёте больше клиентов'),
                                        ('3', 'И', 'больше отдыхаете'))),
        chat=[('_q', 0, 'Быстрый кератин — это же плохой сервис?', 'l', Q),
              ('how', .2, 'Почему я всё-таки рекомендую ускоряться?', 'r', K),
              ('talk', .4, 'Говорят: за что тогда платит клиент, если всё быстро?', 'r', K),
              ('pay', .2, 'Платёжеспособный клиент ценит своё время — он платит за результат', 'r', K),
              ('more', .4, 'А вы возьмёте больше клиентов, больше заработаете или отдохнёте', 'r', K),
              ('more', 8.0, 'Ради этого мы и работаем', 'r', K)],
        end='sub_useful',
        myth=('myth', 'Быстрый кератин — плохой сервис', 'Клиент платит за результат и ценит своё время'),
        subfix=[(r'Все же способный', 'Платёжеспособный'), (r'вообще платят', 'сейчас платят')],
        mean=['jk', 'speed', 'wbl', 'courses'],
        itog='Клиент платит за результат. Быстрее — больше клиентов, денег и отдыха',
        myth_real=('Быстрый кератин — плохой сервис', 'Клиент платит за результат и ценит своё время')),
    'g19': dict(
        cov={'a': L([('Профессионализм', w_)], [('= температура', i_)], [('+ проводки', i_)]),
             'b': L([('Покраснения', w_)], [('после кератина?', w_)], [('Предупреди', i_)]),
             'c': L([('Запах в лицо', w_)], [('клиентке?', w_)], [('Убери так', i_)])},
        bands=[('prof', 'ПРОФЕССИОНАЛИЗМ', 'температура + количество проводок'), ('face', 'ОТ ЛИЦА', 'чтобы не было запаха'),
               ('towel', 'ПОПАЛИ НА КОЖУ?', 'уберите полотенчиком'), ('curl', 'ПРЕДУПРЕДИТЕ', 'могут быть покраснения'),
               ('agree', 'КУДРЯВЫЕ КЛИЕНТЫ', 'обычно на всё согласны')],
        cheat=('КОМФОРТ КЛИЕНТКИ', _K, (('1', 'Волосы', 'убрать от лица'), ('2', 'Попали на кожу', 'полотенчиком'),
                                        ('3', 'Сильно вьются', 'предупредить о покраснениях'))),
        chat=[('_q', 0, 'Как сделать кератин комфортным для клиентки?', 'l', Q),
              ('prof', .3, 'Профессионализм — правильная температура утюга и количество проводок', 'r', K),
              ('face', .3, 'Убираем волосы от лица клиента — чтобы не было запаха', 'r', K),
              ('towel', .2, 'Попали на кожу головы — уберите полотенчиком', 'r', K),
              ('curl', .4, 'Сильно вьются — предупредите: могут быть покраснения, они быстро проходят', 'r', K),
              ('agree', .3, 'Такие клиенты обычно на всё согласны', 'r', K)],
        myth=('myth', '-', '-'),
        mean=['jk_cheap', 'curly', 'wbl', 'courses'],
        itog='Профессионализм — температура и проводки. И забота о комфорте клиентки',
        subfix=[(r'с клиента необходимости', 'с клиентом необходимость'), (r'покраснения\. Которые', 'покраснения, которые'), (r'быстро проводят', 'быстро проходят'), (r'мы их не прав\.', 'мы их не прорабатываем.')]),
    'g20': dict(
        cov={'a': L([('Не мою волосы', w_)], [('перед кератином', i_)]),
             'b': L([('Мыть перед', w_)], [('кератином?', w_)], [('Официально — нет', i_)]),
             'c': L([('Клиентка уйдёт', w_)], [('с чистыми', i_)], [('волосами', i_)])},
        bands=[('why', 'НЕ МОЮ', 'это ускоряет процедуру'), ('two', 'БОЛЬШЕ 2 ЛЕТ', 'результаты превосходные'),
               ('off', 'ОФИЦИАЛЬНО', 'техника бренда Jkeratin'), ('dirty', 'ГРЯЗНЫЕ ВОЛОСЫ?', 'можно намыть — но дольше'),
               ('talk', 'ОБСУДИТЕ', 'с клиентом'), ('clean', 'В КОНЦЕ', 'клиент уйдёт с чистыми волосами')],
        end='sub_useful',
        cheat=('МОЮ — ПОСЛЕ', _K, (('1', 'Быстрее', 'процедура короче'), ('2', 'Официально', 'техника Jkeratin'),
                                   ('3', 'Мою в конце', 'клиент с чистыми волосами'))),
        chat=[('_q', 0, 'Мыть волосы перед кератином?', 'l', Q),
              ('why', .3, 'Не мою — это очень ускоряет процедуру', 'r', K),
              ('two', .2, 'Работаю так больше двух лет, результаты превосходные', 'r', K),
              ('off', .2, 'Это официальная техника бренда Jkeratin', 'r', K),
              ('dirty', .4, 'Грязные и некомфортно? Можно намыть и высушить — но это дольше', 'r', K),
              ('talk', .2, 'Обсудите это с клиентом', 'r', K),
              ('clean', .2, 'Клиент уйдёт с чистыми волосами — намоете в конце', 'r', K)],
        myth=('myth', '-', '-'),
        subfix=[(r'волосы с шампунем', 'волосы шампунем'), (r'превосходны\.', 'превосходные.')],
        mean=['jk', 'speed', 'wbl'],
        itog='Не мою перед кератином — быстрее. Мою в конце: клиент уходит с чистыми волосами',
        myth_real=('Перед кератином волосы обязательно мыть', 'Официальная техника Jkeratin: мою в конце процедуры')),
})


if __name__ == '__main__':
    mode = sys.argv[1]
    for k in sys.argv[2:]:
        m, fn, ev, opt, plan = gen12(k)
        if mode == 'sheet':
            ts = [x for x in [0.0, 1.5, 3.3] + list(np.arange(5.0, m.dur, max(1.2, m.dur / 18))) + [m.dur - 2.5, m.dur - .6] if x < m.dur - .1]
            sheet2('n' + k, fn, ts, G2 + f'sheet12_{k}.jpg', scale=.2, per=8)
            print('sheet', k, [(round(a, 1), kk) for a, b, kk in plan], flush=True)
        elif mode == 'plan':
            print(k, [(round(a, 1), round(b, 1), kk) for a, b, kk in plan])
        else:
            os.makedirs(G2 + 'out12', exist_ok=True)
            n = run2('n' + k, fn, ev, G2 + f'out12/{k}.mp4', **opt)
            print('render', k, n, flush=True)
