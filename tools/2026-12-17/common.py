from eng import *

# Таймлайн основы (сек): A хук 0–3 · B 3–8.5 · C 8.5–16 · D 16–24 · E 24–30.5
TXT = dict(
    hook=('Расчёска стоит —', 'утюг работает'),
    b=('Расчёску фиксируем', 'на одном месте'),
    c=('И делаем быстро', 'много проводок'),
    d=('Не бойтесь проводок —', 'бойтесь температуры'),
    e=('Так прядь выпрямляется', 'быстрее и качественнее'),
    end=('Подписывайтесь —', 'покажу всю технику'),
)


def shine(fr, x, y, w, h, r, p, strength=.45, width=80, slope=.35):
    if p <= 0 or p >= 1:
        return
    x, y, w, h = int(x), int(y), int(w), int(h)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    bx = lerp(-w * .3 - 200, w + 200, p)
    ys, xs = np.mgrid[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = np.exp(-((xs - bx + ys * slope) / width) ** 2) * strength
    a *= rrmask(w, h, int(r))[y0 - y:y1 - y, x0 - x:x1 - x]
    roi = fr[y0:y1, x0:x1].astype(np.float32)
    fr[y0:y1, x0:x1] = np.clip(roi + (255 - roi) * a[..., None], 0, 255).astype(np.uint8)


def border_spr(w, h, r, a=.85, lw=2.5, color='white'):
    c = Canvas(w, h)
    def f(ctx):
        rr(ctx, lw / 2, lw / 2, w - lw, h - lw, r - lw / 2)
        rgb(ctx, color, a); ctx.set_line_width(lw); ctx.stroke()
    c.cairo(f)
    return c.a


def grad_circle(d, txt=None, size=None, weight='ExtraBold', icon=None, color='white'):
    c = Canvas(d, d)
    def f(ctx):
        cgrad(ctx, 0, 0, d, d); ctx.arc(d / 2, d / 2, d / 2, 0, 2 * math.pi); ctx.fill()
        rgb(ctx, color)
        ctx.set_line_width(d * .09); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        if icon == 'plus':
            k = d * .22
            ctx.move_to(d / 2 - k, d / 2); ctx.line_to(d / 2 + k, d / 2)
            ctx.move_to(d / 2, d / 2 - k); ctx.line_to(d / 2, d / 2 + k); ctx.stroke()
        if icon == 'check':
            ctx.move_to(d * .29, d * .52); ctx.line_to(d * .44, d * .66); ctx.line_to(d * .72, d * .36); ctx.stroke()
    c.cairo(f)
    if txt:
        m = tmask(txt, size, weight)
        c.mask(m, (d - m.shape[1]) / 2, (d - m.shape[0]) / 2 - size * .02, color=C[color])
    return c.a


def pill(w, h, txt, size, weight='Bold', fill='grad', tcolor='white', sp=2, r=None):
    c = Canvas(w, h)
    r = h / 2 if r is None else r
    def f(ctx):
        rr(ctx, 0, 0, w, h, r)
        if fill == 'grad':
            cgrad(ctx, 0, 0, w, h)
        else:
            rgb(ctx, fill)
        ctx.fill()
    c.cairo(f)
    m = tmask(txt, size, weight, sp)
    c.mask(m, (w - m.shape[1]) / 2, (h - m.shape[0]) / 2, color=C[tcolor])
    return c.a


def text_spr(txt, size, weight='Bold', color='ink', sp=0, img=None, stroke=0, scolor='ink'):
    m = tmask(txt, size, weight, sp, stroke) if stroke else tmask(txt, size, weight, sp)
    c = Canvas(m.shape[1] + 4, m.shape[0] + 4)
    c.text(txt, 2 + stroke, 2 + stroke, size, weight, color=C[color] if isinstance(color, str) else color,
           img=img, sp=sp, stroke=stroke, scolor=C[scolor] if stroke else None)
    return c.a
