# Движок оформления роликов Keratin.Expert: спрайты, стекло, анимация, звук.
import cv2, numpy as np, cairocffi as cairo, math, functools, subprocess, wave
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FD = '/home/claude/src/fonts/Montserrat-%s.ttf'
BASE = '/home/claude/src/work/base.mp4'
MUSIC = '/home/claude/src/work/music.wav'


def hexc(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


C = {k: hexc(v) for k, v in dict(
    mint='18d4b2', deep='116e66', teal='148c82', teal2='15a69a', aqua='1bcfc0', aqual='21e8d7',
    ink='0A2F2A', ink2='1A4038', muted='6B8F86', surface='F8FCFB', soft='E3FAF5', blush='FCE1EA',
    peach='FFE3D6', cream='FFF3EC', white='ffffff').items()}
GSTOPS = [(0, '18d4b2'), (.29, '116e66'), (.5, '148c82'), (.68, '15a69a'), (.85, '1bcfc0'), (1, '21e8d7')]


@functools.lru_cache(None)
def font(w, s):
    return ImageFont.truetype(FD % w, s)


# ---------- math ----------
def clamp(v, a=0., b=1.):
    return a if v < a else b if v > b else v


def prog(t, t0, d):
    return clamp((t - t0) / d) if d > 0 else (1. if t >= t0 else 0.)


def eo3(p): return 1 - (1 - p) ** 3
def ei3(p): return p ** 3
def eio(p): return 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2


def eback(p, s=1.70158):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


def lerp(a, b, p): return a + (b - a) * p


def life(t, t0, t1, din=.45, dout=.3):
    """(p_in, p_out, visible)"""
    if t < t0 or t > t1 + dout:
        return 0., 1., False
    return prog(t, t0, din), prog(t, t1, dout), True


# ---------- gradient ----------
def grad_rgb(w, h, ang=52, stops=GSTOPS):
    a = math.radians(ang)
    dx, dy = math.sin(a), -math.cos(a)
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    L = abs(w * dx) + abs(h * dy)
    t = np.clip(((xs - w / 2) * dx + (ys - h / 2) * dy) / L + .5, 0, 1)
    pos = [s[0] for s in stops]
    cols = np.array([hexc(s[1]) for s in stops], np.float32)
    out = np.zeros((h, w, 3), np.float32)
    for c in range(3):
        out[..., c] = np.interp(t, pos, cols[:, c])
    return out


# ---------- canvas (premultiplied float BGRA 0..1) ----------
class Canvas:
    def __init__(s, w, h):
        s.w, s.h = int(w), int(h)
        s.a = np.zeros((s.h, s.w, 4), np.float32)

    def over(s, src, x=0, y=0):
        x, y = int(round(x)), int(round(y))
        h, w = src.shape[:2]
        x0, y0, x1, y1 = max(0, x), max(0, y), min(s.w, x + w), min(s.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        sp = src[y0 - y:y1 - y, x0 - x:x1 - x]
        d = s.a[y0:y1, x0:x1]
        s.a[y0:y1, x0:x1] = sp + d * (1 - sp[..., 3:4])

    def mask(s, m, x, y, color=None, img=None, op=1.):
        """m: float 0..1 (h,w); color RGB tuple or img RGB float(h,w,3) 0..255"""
        h, w = m.shape
        src = np.zeros((h, w, 4), np.float32)
        a = m * op
        if img is not None:
            rgb = img[:h, :w, ::-1] / 255.
        else:
            rgb = np.array(color[::-1], np.float32) / 255.
        src[..., :3] = rgb * a[..., None]
        src[..., 3] = a
        s.over(src, x, y)

    def cairo(s, fn):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, s.w, s.h)
        ctx = cairo.Context(surf)
        ctx.set_antialias(cairo.ANTIALIAS_BEST)
        fn(ctx)
        surf.flush()
        st = surf.get_stride()
        arr = np.frombuffer(surf.get_data(), np.uint8).reshape(s.h, st // 4, 4)[:, :s.w].astype(np.float32) / 255.
        s.over(arr)

    def text(s, txt, x, y, size, weight='Bold', color=C['ink'], img=None, sp=0, op=1., stroke=0, scolor=None):
        if stroke:
            m = tmask(txt, size, weight, sp, stroke)
            s.mask(m, x - stroke, y - stroke, color=scolor or C['ink'], op=op)
        m = tmask(txt, size, weight, sp)
        if isinstance(img, str):  # 'grad' -> фирменный градиент по тексту
            img = grad_rgb(m.shape[1], m.shape[0], ang=70)
        elif img is not None:
            img = cv2.resize(img, (m.shape[1], m.shape[0]))
        s.mask(m, x, y, color=color, img=img, op=op)
        return m.shape[1]

    def shadow(s, blur=24, op=.28, dy=14, color=C['ink']):
        a = s.a[..., 3].copy()
        pad = blur * 3
        big = np.zeros((s.h + 2 * pad, s.w + 2 * pad), np.float32)
        big[pad:pad + s.h, pad:pad + s.w] = a
        big = cv2.GaussianBlur(big, (0, 0), blur)
        c = Canvas(s.w + 2 * pad, s.h + 2 * pad + dy)
        c.mask(big, 0, dy, color=color, op=op)
        c.over(s.a, pad, pad)
        return c, pad

    @property
    def spr(s):
        return s.a


@functools.lru_cache(maxsize=4096)
def _tmask(txt, size, weight, sp, stroke):
    f = font(weight, size)
    asc, desc = f.getmetrics()
    if sp:
        width = int(sum(f.getlength(ch) + sp for ch in txt) - sp) + 2 * stroke + 8
    else:
        width = int(f.getlength(txt)) + 2 * stroke + 8
    h = asc + desc + 2 * stroke + 4
    im = Image.new('L', (width, h), 0)
    d = ImageDraw.Draw(im)
    if sp:
        xx = stroke + 2
        for ch in txt:
            d.text((xx, stroke + 2), ch, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
            xx += f.getlength(ch) + sp
    else:
        d.text((stroke + 2, stroke + 2), txt, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
    return (np.array(im).astype(np.float32) / 255.)


def tmask(txt, size, weight='Bold', sp=0, stroke=0):
    return _tmask(txt, size, weight, sp, stroke)


def twidth(txt, size, weight='Bold', sp=0):
    f = font(weight, size)
    if sp:
        return sum(f.getlength(ch) + sp for ch in txt) - sp
    return f.getlength(txt)


def fit_size(lines, maxw, size, weight='Bold', sp=0):
    while size > 20 and max(twidth(l, size, weight, sp) for l in lines) > maxw:
        size -= 2
    return size


# ---------- cairo helpers ----------
def rr(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def rgb(ctx, name_or_tuple, a=1.):
    c = C[name_or_tuple] if isinstance(name_or_tuple, str) else name_or_tuple
    ctx.set_source_rgba(c[0] / 255, c[1] / 255, c[2] / 255, a)


def cgrad(ctx, x, y, w, h, ang=52, a=1.):
    an = math.radians(ang)
    dx, dy = math.sin(an), -math.cos(an)
    L = abs(w * dx) + abs(h * dy)
    cx, cy = x + w / 2, y + h / 2
    g = cairo.LinearGradient(cx - dx * L / 2, cy - dy * L / 2, cx + dx * L / 2, cy + dy * L / 2)
    for p, hx in GSTOPS:
        c = hexc(hx)
        g.add_color_stop_rgba(p, c[0] / 255, c[1] / 255, c[2] / 255, a)
    ctx.set_source(g)


@functools.lru_cache(maxsize=512)
def rrmask(w, h, r):
    c = Canvas(w, h)
    def f(ctx):
        rr(ctx, 0, 0, w, h, r); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    c.cairo(f)
    return c.a[..., 3].copy()


# ---------- compositing onto frames ----------
def blit(fr, spr, x, y, alpha=1., scale=1., sx=None, sy=None, anchor=(0, 0), rot=0., clipw=None, cliph=None):
    if alpha <= 0.003:
        return
    if clipw is not None:
        spr = spr[:, :max(0, int(clipw))]
    if cliph is not None:
        spr = spr[:max(0, int(cliph))]
    if spr.shape[0] < 1 or spr.shape[1] < 1:
        return
    sx = scale if sx is None else sx
    sy = scale if sy is None else sy
    h0, w0 = spr.shape[:2]
    if abs(sx - 1) > 1e-3 or abs(sy - 1) > 1e-3:
        nw, nh = max(1, int(w0 * sx)), max(1, int(h0 * sy))
        spr = cv2.resize(spr, (nw, nh), interpolation=cv2.INTER_LINEAR)
    if abs(rot) > .01:
        h1, w1 = spr.shape[:2]
        M = cv2.getRotationMatrix2D((w1 / 2, h1 / 2), rot, 1)
        cs, sn = abs(M[0, 0]), abs(M[0, 1])
        nw, nh = int(h1 * sn + w1 * cs) + 2, int(h1 * cs + w1 * sn) + 2
        M[0, 2] += nw / 2 - w1 / 2
        M[1, 2] += nh / 2 - h1 / 2
        spr = cv2.warpAffine(spr, M, (nw, nh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        x -= (nw - w1) / 2 * (1 - 2 * anchor[0]) if False else 0
    h, w = spr.shape[:2]
    # anchor relative to scaled size (anchored on original layout box)
    x = int(round(x - anchor[0] * w))
    y = int(round(y - anchor[1] * h))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]
    roi = fr[y0:y1, x0:x1].astype(np.float32) / 255.
    a = s[..., 3:4] * alpha
    out = roi * (1 - a) + s[..., :3] * alpha
    fr[y0:y1, x0:x1] = np.clip(out * 255 + .5, 0, 255).astype(np.uint8)


def glass(fr, x, y, w, h, r, alpha=1., tint=C['white'], ta=.5, blur=14, bright=1.0):
    x, y, w, h = int(round(x)), int(round(y)), int(round(w)), int(round(h))
    if w < 4 or h < 4 or alpha <= .003:
        return
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    pad = 40
    X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)
    roi = fr[Y0:Y1, X0:X1]
    sm = cv2.resize(roi, (max(1, (X1 - X0) // 6), max(1, (Y1 - Y0) // 6)), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), blur / 6)
    up = cv2.resize(sm, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_LINEAR)[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0].astype(np.float32)
    up = up * bright * (1 - ta) + np.array(tint[::-1], np.float32) * ta
    m = rrmask(w, h, int(r))[y0 - y:y1 - y, x0 - x:x1 - x][..., None] * alpha
    base = fr[y0:y1, x0:x1].astype(np.float32)
    fr[y0:y1, x0:x1] = np.clip(base * (1 - m) + up * m, 0, 255).astype(np.uint8)


@functools.lru_cache(maxsize=256)
def shadow_spr(w, h, r, blur=26, op=.30, dy=16, color='ink'):
    pad = blur * 3
    m = np.zeros((h + 2 * pad, w + 2 * pad), np.float32)
    m[pad:pad + h, pad:pad + w] = rrmask(w, h, r)
    m = cv2.GaussianBlur(m, (0, 0), blur)
    c = Canvas(w + 2 * pad, h + 2 * pad)
    c.mask(m, 0, 0, color=C[color], op=op)
    return c.a, pad, dy


def drop_shadow(fr, x, y, w, h, r, alpha=1., **kw):
    s, pad, dy = shadow_spr(int(w), int(h), int(r), **kw)
    blit(fr, s, x - pad, y - pad + dy, alpha=alpha)


def zoom(fr, z, cx=W / 2, cy=H / 2):
    if abs(z - 1) < 1e-3:
        return fr
    M = np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]])
    return cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def flash(fr, a, color=(255, 255, 255)):
    if a <= .003:
        return fr
    ov = np.empty_like(fr); ov[:] = color[::-1]
    return cv2.addWeighted(fr, 1 - a, ov, a, 0)


def blur_dark(fr, p, dark=.35):
    if p <= .003:
        return fr
    sm = cv2.resize(fr, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
    sm = cv2.GaussianBlur(sm, (0, 0), 1 + 4 * p)
    up = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)
    ink = np.empty_like(fr); ink[:] = C['ink'][::-1]
    up = cv2.addWeighted(up, 1 - dark, ink, dark, 0)
    return cv2.addWeighted(fr, 1 - p, up, p, 0)


# ---------- sound ----------
SR = 48000


def _env(n, atk, dec):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(atk, 1e-4)) * np.exp(-t / dec)


def sfx(kind):
    rng = np.random.default_rng(7)
    if kind == 'pop':
        n = int(.09 * SR); t = np.arange(n) / SR
        f = 1100 * np.exp(-t * 18) + 380
        return .45 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, .002, .03)
    if kind == 'blip':
        n = int(.16 * SR); t = np.arange(n) / SR
        f = np.where(t < .06, 880, 1320)
        return .32 * np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, .002, .06)
    if kind == 'tick':
        n = int(.03 * SR); t = np.arange(n) / SR
        return .22 * np.sin(2 * np.pi * 3200 * t) * _env(n, .0005, .008)
    if kind == 'whoosh':
        n = int(.38 * SR)
        x = rng.standard_normal(n)
        k = np.hanning(41); k /= k.sum()
        x = np.convolve(x, k, 'same')
        e = np.sin(np.linspace(0, np.pi, n)) ** 2
        return .55 * x * e
    if kind == 'ding':
        n = int(.6 * SR); t = np.arange(n) / SR
        return .16 * (np.sin(2 * np.pi * 1568 * t) + .6 * np.sin(2 * np.pi * 2093 * t)) * _env(n, .002, .22)
    if kind == 'swish':
        n = int(.22 * SR)
        x = rng.standard_normal(n)
        k = np.hanning(15); k /= k.sum()
        x = np.convolve(x, k, 'same')
        e = np.sin(np.linspace(0, np.pi, n)) ** 3
        return .35 * x * e
    raise ValueError(kind)


def mix_audio(events, out, music_gain=.8):
    with wave.open(MUSIC) as wf:
        ch, sr, n = wf.getnchannels(), wf.getframerate(), wf.getnframes()
        a = np.frombuffer(wf.readframes(n), np.int16).reshape(-1, ch).astype(np.float32) / 32768
    a = a * music_gain
    for t, k in events:
        s = sfx(k)
        i = int(t * sr)
        j = min(len(a), i + len(s))
        if i < len(a):
            a[i:j] += s[:j - i, None]
    a = np.clip(a, -1, 1)
    with wave.open(out, 'wb') as wf:
        wf.setnchannels(ch); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((a * 32767).astype(np.int16).tobytes())


# ---------- run ----------
def render(fn, events, out, wav):
    mix_audio(events, wav)
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', BASE, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-i', wav, '-map', '0:v', '-map', '1:a',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-maxrate', '9M', '-bufsize', '18M',
                            '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out],
                           stdin=subprocess.PIPE)
    n = 0
    sz = W * H * 3
    while True:
        buf = dec.stdout.read(sz)
        if len(buf) < sz:
            break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
        r = fn(n / FPS, fr)
        enc.stdin.write((fr if r is None else r).tobytes())
        n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    return n


def still(fn, t, path, scale=.5):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', BASE, '-frames:v', '1', '-f', 'rawvideo',
                        '-pix_fmt', 'bgr24', '-'], capture_output=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(H, W, 3).copy()
    r = fn(t, fr)
    fr = fr if r is None else r
    if scale != 1:
        fr = cv2.resize(fr, (int(W * scale), int(H * scale)), interpolation=cv2.INTER_AREA)
    cv2.imwrite(path, fr, [cv2.IMWRITE_JPEG_QUALITY, 88])
    return fr


def sheet(fn, times, path, scale=.3):
    ims = []
    for t in times:
        im = still(fn, t, '/tmp/_s.jpg', scale)
        cv2.putText(im, f'{t:.1f}', (8, 30), 0, .9, (0, 0, 255), 2)
        ims.append(im)
    per = 6
    rows = []
    for i in range(0, len(ims), per):
        r = ims[i:i + per]
        r += [np.zeros_like(ims[0])] * (per - len(r))
        rows.append(np.hstack(r))
    cv2.imwrite(path, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
