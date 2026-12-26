# Набор фирменных элементов для роликов Кати (группы с 17.12): плашки бренда, шкала шагов, лента сплита,
# переписка, миф/правда, ошибка/правильно, стеклянные карточки, шпаргалка, субтитры, рендер с уникализацией.
import sys, json, subprocess, wave, functools, re
sys.path.insert(0, '/home/claude/src'); sys.path.insert(0, '/home/claude/g1')
from ov import *          # eng + common + emoji, text_emo, hair_icon, life/prog/eo3...

G2 = '/home/claude/g2/'


class Meta2:
    def __init__(s, name):
        m = json.load(open(G2 + f'{name}_meta.json'))
        s.name, s.dur, s.clips, s.words = name, m['dur'], m['clips'], m['words']

    def T(s, tag):
        cs = [c for c in s.clips if c['tag'] == tag]
        return cs[0]['t0'], cs[-1]['t1']

    def has(s, tag):
        return any(c['tag'] == tag for c in s.clips)

    def clip(s, t):
        for c in s.clips:
            if c['t0'] <= t < c['t1']:
                return c
        return s.clips[-1]

    def kind(s, t):
        return s.clip(t)['kind']

    def word_t(s, word, after=0.):
        for w in s.words:
            if w['s'] >= after - .01 and _n(w['w']).startswith(_n(word)):
                return w['s']
        return None


def _n(x):
    return re.sub(r'[^а-яёa-z0-9]', '', x.lower())


# ---------- базовые плашки ----------
def dark_bar(parts, size=44, padx=30, h=None, weight='ExtraBold', fill='ink', r=22, op=.94):
    ws = [twidth(tx, size, weight) for tx, _ in parts]
    w = int(sum(ws) + 2 * padx + 4)
    h = h or int(size * 1.9)
    c = Canvas(w, h)
    def f(x):
        rr(x, 0, 0, w, h, r)
        if fill == 'grad':
            cgrad(x, 0, 0, w, h)
        else:
            rgb(x, fill, op)
        x.fill()
    c.cairo(f)
    xx = padx
    for (tx, col), ww in zip(parts, ws):
        c.text(tx, xx, (h - size * 1.25) / 2, size, weight, color=C[col] if col != 'grad' else None, img='grad' if col == 'grad' else None)
        xx += ww
    return c.a


BRAND = {
    'sub_katya': ('plus', 'Катя Стриж, подпишись', 'эксперт по кератину'),
    'sub_ke': ('plus', 'Keratin.Expert, подпишись', '@keratin.expert'),
    'jk': ('💚', 'Любимый бренд Jkeratin', 'заказывай у нас по выгодным ценам'),
    'share': ('📩', 'Отправь тому,', 'кому это интересно'),
    'course': ('🎓', 'Хочешь стать экспертом, как я?', 'онлайн-курсы 500–2000 ₽ · ссылка в шапке'),
    'since': ('✨', 'Катя Стриж · эксперт по кератину', 'обучаю с 2013 года'),
    'since_ke': ('✨', 'Keratin.Expert', 'обучаем с 2013 года'),
    'first180': ('🔥', 'Первыми в России начали обучать', 'на температуре от 180° · с 2014 года'),
    'students': ('🎓', 'Более 3 500 учеников', 'Катя Стриж · Keratin.Expert'),
    'leader': ('🏆', 'Лидер продаж бренда Jkeratin', 'Keratin.Expert'),
}


@functools.lru_cache(None)
def brand(kind, style='ink', s1=40, s2=29, maxw=960):
    icon, l1, l2 = BRAND[kind]
    D = 86
    w = int(max(twidth(l1, s1, 'ExtraBold'), twidth(l2, s2, 'SemiBold')) + D + 34 + 50)
    w = min(maxw, w)
    h = 132
    c = Canvas(w, h)
    def f(x):
        rr(x, 0, 0, w, h, 30)
        if style == 'ink':
            rgb(x, 'ink', .94)
        elif style == 'cream':
            rgb(x, 'cream', .97)
        else:
            rgb(x, 'white', .94)
        x.fill()
        if style != 'ink':
            x.save(); rr(x, 0, 0, w, h, 30); x.clip(); cgrad(x, 0, 0, 12, h); x.rectangle(0, 0, 12, h); x.fill(); x.restore()
    c.cairo(f)
    if icon == 'plus':
        c.over(grad_circle(D, icon='plus'), 22, (h - D) / 2)
    else:
        c.cairo(lambda x: (cgrad(x, 22, (h - D) / 2, D, D), x.arc(22 + D / 2, h / 2, D / 2, 0, 2 * math.pi), x.fill()))
        e = emoji(icon, 52)
        c.over(e, 22 + (D - 52) / 2, (h - 52) / 2)
    tc1 = C['white'] if style == 'ink' else C['ink']
    tc2 = C['aqual'] if style == 'ink' else C['deep']
    c.text(l1, D + 44, 20, s1, 'ExtraBold', color=tc1)
    c.text(l2, D + 46, 74, s2, 'SemiBold', color=tc2)
    return c.a


@functools.lru_cache(None)
def order_pill():
    return pill(430, 78, 'ЗАКАЖИ СЕЙЧАС', 32, 'ExtraBold', sp=2)


def slide_in(fr, spr, x, y, t, t0, t1, d=.45, frm='left', alpha=1.):
    """плашка выезжает и уезжает; возвращает видна ли"""
    pi, po, v = life(t, t0, t1, d, .3)
    if not v:
        return False
    if frm == 'left':
        blit(fr, spr, x + lerp(-spr.shape[1] - 80, 0, eback(pi, 1.0)) + lerp(0, -40, ei3(po)), y, alpha * (1 - po))
    elif frm == 'wipe':
        cw = spr.shape[1] * (eo3(pi) if po == 0 else 1 - ei3(po))
        blit(fr, spr, x, y, alpha, clipw=max(1, cw))
    elif frm == 'pop':
        p = eback(pi, 1.6)
        blit(fr, spr, x + spr.shape[1] / 2, y + spr.shape[0] / 2, alpha * clamp(pi * 3) * (1 - po), max(.01, p) * (1 - .1 * po),
             anchor=(.5, .5))
    elif frm == 'up':
        blit(fr, spr, x, y + lerp(70, 0, eo3(pi)) - 30 * ei3(po), alpha * clamp(pi * 2) * (1 - po))
    return True


# ---------- шкала шагов сверху ----------
def progress(fr, t, steps, alpha, y=92, x=60, w=960, label=None, lab_y=None):
    """steps: [(name, t0, t1)]"""
    if alpha <= 0:
        return
    n = len(steps); gap = 14; sw = (w - gap * (n - 1)) / n
    bar = Canvas(w, 14)
    def f(ctx):
        for i, (_, s0, s1) in enumerate(steps):
            xx = i * (sw + gap)
            rr(ctx, xx, 2, sw, 10, 5); rgb(ctx, 'white', .45); ctx.fill()
            p = eio(prog(t, s0, max(.1, s1 - s0)))
            if p > 0:
                rr(ctx, xx, 2, max(10, sw * p), 10, 5); cgrad(ctx, xx, 0, sw, 14, ang=90); ctx.fill()
    bar.cairo(f)
    drop_shadow(fr, x, y, w, 14, 7, alpha=alpha * .5, blur=8, op=.35, dy=2)
    blit(fr, bar.a, x, y, alpha)
    if label:
        cur = 0
        for i, (_, s0, s1) in enumerate(steps):
            if t >= s0 - .05:
                cur = i
        blit(fr, step_label(label, cur + 1 if t >= steps[0][1] - .05 else 0, n), x, lab_y or y + 26, alpha)


@functools.lru_cache(None)
def step_label(label, i, n):
    txt = f'{label} · {i} ИЗ {n}' if i else label
    c = Canvas(int(twidth(txt, 24, 'Bold', 3) + 36), 46)
    c.cairo(lambda x: (rr(x, 0, 0, c.w, 46, 23), rgb(x, 'ink', .82), x.fill()))
    c.text(txt, 18, 8, 24, 'Bold', color=C['white'], sp=3)
    return c.a


# ---------- лента на стыке сплита ----------
BY, BH = 905, 110


@functools.lru_cache(None)
def band(num, title, right=None, icon=None):
    c = Canvas(W, BH)
    c.cairo(lambda x: (rgb(x, 'ink', .94), x.rectangle(0, 0, W, BH), x.fill(), cgrad(x, 0, 0, W, 6), x.rectangle(0, 0, W, 5), x.fill(),
                       cgrad(x, 0, BH - 5, W, 5), x.rectangle(0, BH - 5, W, 5), x.fill()))
    xx = 36
    if num:
        T_ = 78
        c.cairo(lambda x: (rr(x, xx, (BH - T_) / 2, T_, T_, 20), cgrad(x, xx, 0, T_, BH), x.fill()))
        mm = tmask(num, 42, 'Black'); c.mask(mm, xx + (T_ - mm.shape[1]) / 2, (BH - mm.shape[0]) / 2 - 2, color=C['white'])
        xx += T_ + 26
    if icon:
        c.over(hair_icon(icon, 74), xx, (BH - 74) / 2); xx += 74 + 22
    size = 50
    while twidth(title, size, 'Black') > (W - xx - (300 if right else 40)) and size > 30:
        size -= 2
    c.text(title, xx, (BH - size * 1.25) / 2, size, 'Black', color=C['white'], sp=1)
    if right:
        def f(x):
            for k in range(3):
                x0 = 770 + k * 92; hh = 18 + k * 14
                rr(x, x0, BH / 2 - hh / 2, 70, hh, hh / 2)
                if k <= right - 1:
                    cgrad(x, x0, 0, 70, BH)
                else:
                    rgb(x, 'white', .25)
                x.fill()
        c.cairo(f)
    return c.a


def band_show(fr, spr, t, t0, t1, prev_end=None):
    pi, po, v = life(t, t0, t1, .4, .3)
    if not v:
        return
    cw = W * (eo3(pi) if po == 0 else 1 - ei3(po))
    blit(fr, spr, 0, BY, clipw=max(1, cw))


# ---------- подсказка (на платье в верхней половине сплита / в нижней зоне) ----------
@functools.lru_cache(None)
def hint(txt, size=38, fill='white', tcol='ink', emo=None, maxw=960):
    lines = wrap(txt, size, 'Bold', maxw - 80 - (size if emo else 0))
    lh = int(size * 1.28)
    w = int(max(twidth(l, size, 'Bold') for l in lines) + 64 + (size * 1.3 if emo else 0))
    h = lh * len(lines) + 40
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 26), rgb(x, fill, .95), x.fill()))
    xx = 32
    if emo:
        c.over(emoji(emo, int(size * 1.05)), 26, (h - size * 1.05) / 2); xx += size * 1.3
    for i, l in enumerate(lines):
        c.text(l, xx, 18 + i * lh, size, 'Bold', color=C[tcol])
    return c.a


def wrap(txt, size, weight, maxw):
    out, cur = [], ''
    for wd in txt.split():
        tt = (cur + ' ' + wd).strip()
        if twidth(tt, size, weight) > maxw and cur:
            out.append(cur); cur = wd
        else:
            cur = tt
    out.append(cur)
    return out


# ---------- переписка ----------
@functools.lru_cache(None)
def bubble(txt, who='Катя Стриж', side='l', size=40, maxw=860):
    lines = wrap(txt, size, 'SemiBold', maxw - 70)
    lh = int(size * 1.3)
    w = int(max(max(twidth(l, size, 'SemiBold') for l in lines), twidth(who, 24, 'Bold')) + 64)
    h = lh * len(lines) + 70
    c = Canvas(w + 16, h)
    def f(x):
        ox = 16 if side == 'l' else 0
        rr(x, ox, 0, w, h, 34)
        if side == 'l':
            rgb(x, 'white', .97)
        else:
            cgrad(x, ox, 0, w, h)
        x.fill()
        # хвостик
        if side == 'l':
            x.move_to(ox + 2, h - 34); x.curve_to(ox - 4, h - 8, 0, h - 2, 0, h - 2); x.curve_to(12, h, ox + 26, h - 6, ox + 34, h - 4)
            rgb(x, 'white', .97); x.fill()
        else:
            x.move_to(w - 2, h - 34); x.curve_to(w + 4, h - 8, w + 16, h - 2, w + 16, h - 2); x.curve_to(w + 4, h, w - 26, h - 6, w - 34, h - 4)
            cgrad(x, 0, 0, w + 16, h); x.fill()
    c.cairo(f)
    ox = 16 if side == 'l' else 0
    c.text(who, ox + 32, 14, 24, 'Bold', color=C['teal'] if side == 'l' else C['white'])
    for i, l in enumerate(lines):
        c.text(l, ox + 32, 48 + i * lh, size, 'SemiBold', color=C['ink'] if side == 'l' else C['white'])
    return c.a


@functools.lru_cache(None)
def typing(k):
    c = Canvas(150, 74)
    c.cairo(lambda x: (rr(x, 0, 0, 150, 74, 37), rgb(x, 'white', .95), x.fill()))
    def f(x):
        for i in range(3):
            a = .35 + .65 * (1 if i == k % 3 else 0)
            x.arc(42 + i * 33, 37, 10, 0, 2 * math.pi); rgb(x, 'teal', a); x.fill()
    c.cairo(f)
    return c.a


def chat(fr, t, msgs, x=60, bottom=1580, keep=2, gap=18, typing_d=.45, until=None):
    """msgs: [(t_show, text, side, who)] — показываются по очереди снизу вверх, видны 2 последних"""
    vis = [m for m in msgs if t >= m[0] - typing_d]
    if until is not None and t > until + .35:
        return
    fade_all = 1 - eo3(prog(t, until, .35)) if until is not None else 1
    if not vis:
        return
    y = bottom
    items = []
    last = vis[-1]
    if t < last[0]:   # печатает
        sp = typing(int(t * 6))
        items.append((sp, 1, 0, 'l'))
        vis = vis[:-1]
    for k, m in enumerate(reversed(vis[-keep:])):
        sp = bubble(m[1], m[3] if len(m) > 3 else 'Катя Стриж', m[2])
        p = eo3(prog(t, m[0], .35))
        items.append((sp, clamp(p * 1.5) * (1 if k < keep else 0), 1 - p, m[2]))
    for i, (sp, a, off, side) in enumerate(items):
        y -= sp.shape[0]
        xx = x if side == 'l' else W - 60 - sp.shape[1]
        if i == len(items) - 1 and len(items) > keep:
            a *= .0
        blit(fr, sp, xx, y + 40 * off, a * fade_all)
        y -= gap


# ---------- миф/правда, ошибка/правильно ----------
@functools.lru_cache(None)
def verdict(kind, txt, size=50, w=960):
    lab = {'myth': 'МИФ', 'truth': 'ПРАВДА', 'bad': 'ОШИБКА', 'good': 'ПРАВИЛЬНО'}[kind]
    emo = {'myth': '❌', 'truth': '✅', 'bad': '❌', 'good': '✅'}[kind]
    lines = wrap(txt, size, 'ExtraBold', w - 90)
    lh = int(size * 1.22)
    h = 112 + lh * len(lines) + 34
    c = Canvas(w, h)
    bg = 'blush' if kind in ('myth', 'bad') else 'cream'
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 36), rgb(x, bg, .97), x.fill()))
    lw = int(twidth(lab, 30, 'Black', 4) + 50)
    if kind in ('myth', 'bad'):
        c.cairo(lambda x: (rr(x, 40, 32, lw, 56, 28), rgb(x, (0.86, 0.2, 0.3)), x.fill()))
    else:
        c.cairo(lambda x: (rr(x, 40, 32, lw, 56, 28), cgrad(x, 40, 32, lw, 56), x.fill()))
    c.text(lab, 65, 41, 30, 'Black', color=C['white'], sp=4)
    c.over(emoji(emo, 50), 40 + lw + 16, 35)
    for i, l in enumerate(lines):
        c.text(l, 44, 112 + i * lh, size, 'ExtraBold', color=C['ink'])
    return c.a, [(44, 112 + i * lh + size * .62, twidth(l, size, 'ExtraBold')) for i, l in enumerate(lines)]


def strike(fr, x, y, segs, p, color=(60, 50, 220)):
    """перечёркивание строк, p 0..1"""
    tot = sum(s[2] for s in segs)
    acc = 0
    for sx, sy, sw in segs:
        q = clamp((p * tot - acc) / sw)
        acc += sw
        if q > 0:
            cv2.line(fr, (int(x + sx - 6), int(y + sy)), (int(x + sx - 6 + (sw + 12) * q), int(y + sy)), color, 9, cv2.LINE_AA)


# ---------- стеклянная карточка вопроса ----------
@functools.lru_cache(None)
def qcard(num, title, sub=None, w=960):
    lines = wrap(title, 50, 'ExtraBold', w - 230)
    lh = 62
    h = max(170, 44 + lh * len(lines) + (54 if sub else 0) + 30)
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 36), rgb(x, 'white', .93), x.fill()))
    B_ = 118
    c.cairo(lambda x: (rr(x, 30, (h - B_) / 2, B_, B_, 30), cgrad(x, 30, 0, B_, h), x.fill()))
    mm = tmask(num, 60, 'Black'); c.mask(mm, 30 + (B_ - mm.shape[1]) / 2, (h - mm.shape[0]) / 2 - 3, color=C['white'])
    y0 = (h - (lh * len(lines) + (54 if sub else 0))) / 2
    for i, l in enumerate(lines):
        c.text(l, 180, y0 + i * lh, 50, 'ExtraBold', color=C['ink'])
    if sub:
        c.text(sub, 182, y0 + lh * len(lines) + 6, 32, 'SemiBold', color=C['deep'])
    return c.a


# ---------- шпаргалка в финале ----------
@functools.lru_cache(None)
def cheat(title, subtitle, rows, btn='СОХРАНИ ШПАРГАЛКУ', w=940):
    """rows: [(num_or_iconkind, head, sub)]"""
    rh = 190 if len(rows) <= 4 else 150          # 5 пунктов (G54) — плотнее, чтобы карточка и кнопка влезли
    h = 200 + rh * len(rows) + 150
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 40), rgb(x, 'cream', .98), x.fill()))
    c.text(title, 56, 44, 60, 'Black', img='grad', sp=1)
    c.text(subtitle, 58, 124, 27, 'SemiBold', color=C['muted'])
    for i, (k, a, b) in enumerate(rows):
        y = 200 + i * rh
        if k in ('thin', 'mid', 'thick'):
            c.over(hair_icon(k, 100), 56, y)
        else:
            c.cairo(lambda x, y=y: (rr(x, 56, y, 100, 100, 26), cgrad(x, 56, y, 100, 100), x.fill()))
            mm = tmask(k, 52, 'Black'); c.mask(mm, 56 + (100 - mm.shape[1]) / 2, y + (100 - mm.shape[0]) / 2 - 2, color=C['white'])
        c.text(a, 184, y - 2, 46, 'Black', color=C['ink'])
        ls = wrap(b, 30, 'SemiBold', w - 230)
        for j, l in enumerate(ls[:2]):
            c.text(l, 186, y + 62 + j * 38, 30, 'SemiBold', color=C['ink2'])
    return c.a, h


def cheat_show(fr, t, f0, spr, h, btn='СОХРАНИ ШПАРГАЛКУ', foot=None, x=70, top=None):
    pc = eo3(prog(t, f0, .5))
    if pc <= 0:
        return
    y = (top if top is not None else (H - h - 120) / 2 - 40) + 90 * (1 - pc)
    drop_shadow(fr, x, y, 940, h, 40, alpha=pc, blur=30, op=.4)
    blit(fr, spr, x, y, pc)
    bs = eback(prog(t, f0 + .7, .45), 1.8)
    bp = pill(828, 96, btn, 36, 'Bold', sp=3)
    blit(fr, bp, x + 470, y + h - 90, pc, max(.01, bs), anchor=(.5, .5))
    shine(fr, x + 56, y + h - 138, 828, 96, 48, prog(t, f0 + 1.2, .6), .5)
    if foot is not None:
        p2 = eo3(prog(t, f0 + 1.0, .4))
        if p2 > 0:
            blit(fr, foot, x + 470 - foot.shape[1] / 2, y + h + 26 + 30 * (1 - p2), p2)


# ---------- субтитры ----------
def chunks(words, maxc=20, maxw=3):
    out, cur = [], []
    for w in words:
        cur.append(w)
        txt = ' '.join(x['w'] for x in cur)
        if len(cur) >= maxw or len(txt) >= maxc or re.search(r'[.,?!]$', w['w']):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


@functools.lru_cache(None)
def sub_spr(words, act, size=64):
    ws = [w.rstrip('.,') for w in words]
    gap = size * .28
    widths = [twidth(w.upper(), size, 'Black') for w in ws]
    tot = sum(widths) + gap * (len(ws) - 1)
    s = size
    while tot > 940 and s > 40:
        s -= 4; widths = [twidth(w.upper(), s, 'Black') for w in ws]; gap = s * .28; tot = sum(widths) + gap * (len(ws) - 1)
    c = Canvas(int(tot + 30), int(s * 1.5))
    x = 12
    for i, (w, ww) in enumerate(zip(ws, widths)):
        if i == act:
            c.text(w.upper(), x, 6, s, 'Black', img='grad', stroke=6, scolor=C['ink'])
        else:
            c.text(w.upper(), x, 6, s, 'Black', color=C['white'], stroke=6, scolor=C['ink'])
        x += ww + gap
    return c.a


def subs(fr, t, m, y=1440, ok=lambda t: True, chs=None):
    chs = chs or m._chs
    for ch in chs:
        a, b = ch[0]['s'], ch[-1]['e'] + .12
        if a - .03 <= t < b:
            if not ok(t):
                return
            act = 0
            for i, w in enumerate(ch):
                if t >= w['s'] - .03:
                    act = i
            sp = sub_spr(tuple(w['w'] for w in ch), act)
            p = eback(prog(t, a - .03, .18), 2.)
            blit(fr, sp, W / 2, y, 1, max(.01, lerp(.8, 1, p)), anchor=(.5, .5))
            return


# ---------- рендер с уникализацией ----------
def mix_sfx2(name, events, out):
    with wave.open(G2 + f'{name}_mix.wav') as wf:
        ch, sr, n = wf.getnchannels(), wf.getframerate(), wf.getnframes()
        a = np.frombuffer(wf.readframes(n), np.int16).reshape(-1, ch).astype(np.float32) / 32768
    for t, k in events:
        s = sfx(k) * .55
        i = int(t * sr); j = min(len(a), i + len(s))
        if 0 <= i < len(a):
            a[i:j] += s[:j - i, None]
    with wave.open(out, 'wb') as wf:
        wf.setnchannels(ch); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())


GRADES = {
    'neutral': 'eq=contrast=1.03:saturation=1.03',
    'warm': 'colorbalance=rs=.04:gs=.01:bs=-.04:rm=.03:bm=-.03,eq=saturation=1.07:contrast=1.02',
    'cool': 'colorbalance=rs=-.03:bs=.04:bm=.02,eq=saturation=1.02:contrast=1.05:brightness=.01',
    'fresh': 'colorbalance=gs=.02:gm=.02,eq=saturation=1.1:contrast=1.04:gamma=1.02',
}


def run2(base, fn, events, out, speed=1.0, grade='neutral'):
    wav = G2 + 'tmp_' + base + '.wav'
    mix_sfx2(base, events, wav)
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', G2 + f'{base}_base.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    vf = f'setpts=PTS/{speed},fps={FPS},{GRADES[grade]}'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', wav, '-map', '0:v', '-map', '1:a', '-vf', vf, '-af', f'atempo={speed}',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-maxrate', '9M', '-bufsize', '18M', '-pix_fmt', 'yuv420p',
                            '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    n, sz = 0, W * H * 3
    while True:
        b = dec.stdout.read(sz)
        if len(b) < sz:
            break
        fr = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
        r = fn(n / FPS, fr)
        enc.stdin.write((fr if r is None else r).tobytes())
        n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    return n


def sheet2(base, fn, times, path, scale=.2, per=8):
    ims = []
    for t in times:
        p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', G2 + f'{base}_base.mp4', '-frames:v', '1', '-f', 'rawvideo',
                            '-pix_fmt', 'bgr24', '-'], capture_output=True)
        fr = np.frombuffer(p.stdout, np.uint8).reshape(H, W, 3).copy()
        r = fn(t, fr)
        fr = fr if r is None else r
        im = cv2.resize(fr, (int(W * scale), int(H * scale)), interpolation=cv2.INTER_AREA)
        cv2.putText(im, f'{t:.1f}', (6, 26), 0, .8, (0, 0, 255), 2)
        ims.append(im)
    rows = []
    for i in range(0, len(ims), per):
        r = ims[i:i + per]; r += [np.zeros_like(ims[0])] * (per - len(r)); rows.append(np.hstack(r))
    cv2.imwrite(path, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
