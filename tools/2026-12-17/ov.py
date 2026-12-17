# Общие инструменты для 7 вариантов оформления первого видео (толщина волоса → состав)
import sys, json, subprocess, wave, functools
sys.path.insert(0, '/home/claude/src')
from common import *  # eng + виджеты
from PIL import Image, ImageDraw, ImageFont

G1 = '/home/claude/g1/'
EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'


class Meta:
    def __init__(s, name):
        m = json.load(open(G1 + f'{name}_meta.json'))
        s.name, s.dur, s.clips = name, m['dur'], m['clips']
        s.words = [w for w in m['words'] if w['w'] not in ('длительным.', 'быстрее.')]
        s.cuts = [c['t0'] for c in s.clips[1:]]

    def T(s, tag):
        cs = [c for c in s.clips if c['tag'] == tag]
        return cs[0]['t0'], cs[-1]['t1']

    def clip(s, t):
        for c in s.clips:
            if c['t0'] <= t < c['t1']:
                return c
        return s.clips[-1]

    def zone_change(s, t):
        """время последней смены типа кадра (talk/close/final) до t"""
        k = s.clip(t)['kind']
        tt = s.clip(t)['t0']
        for c in reversed(s.clips):
            if c['t0'] < tt and c['kind'] != k:
                break
            if c['t0'] <= t:
                tt = c['t0']
        return tt


@functools.lru_cache(None)
def emoji(ch, size):
    f = ImageFont.truetype(EMO, 109)
    im = Image.new('RGBA', (140, 140))
    ImageDraw.Draw(im).text((4, 4), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox()).resize((size, size), Image.LANCZOS)
    a = np.array(im).astype(np.float32) / 255.
    out = np.zeros((size, size, 4), np.float32)
    out[..., 3] = a[..., 3]
    out[..., :3] = a[..., [2, 1, 0]] * a[..., 3:4]
    return out


def text_emo(txt, size, weight='ExtraBold', color='ink', emo=None, stroke=0, scolor='ink', img=None):
    t = text_spr(txt, size, weight, color, stroke=stroke, scolor=scolor, img=img)
    if not emo:
        return t
    e = emoji(emo, int(size * 1.05))
    c = Canvas(t.shape[1] + e.shape[1] + int(size * .25), max(t.shape[0], e.shape[0] + 6))
    c.over(t, 0, 0)
    c.over(e, t.shape[1] + int(size * .2), (t.shape[0] - e.shape[0]) / 2)
    return c.a


def wipe_trans(fr, t, c, d=.42):
    p = prog(t, c - .2, d)
    if p <= 0 or p >= 1:
        return fr
    cx = lerp(-900, W + 900, eio(p))
    m = np.zeros((H, W), np.uint8)
    bw, sk = 520, 700
    pts = np.array([[cx - bw / 2 + sk / 2, 0], [cx + bw / 2 + sk / 2, 0], [cx + bw / 2 - sk / 2, H], [cx - bw / 2 - sk / 2, H]], np.int32)
    cv2.fillConvexPoly(m, pts, 255, lineType=cv2.LINE_AA)
    a = (m.astype(np.float32) / 255.)[..., None]
    return np.clip(fr.astype(np.float32) * (1 - a) + FULLG[..., ::-1] * a, 0, 255).astype(np.uint8)


FULLG = grad_rgb(W, H, ang=60)

# ---- значок «толщина волоса»: n линий разной толщины ----
@functools.lru_cache(None)
def hair_icon(kind, d=72, on=False):
    c = Canvas(d, d)
    lw = {'thin': 2.2, 'mid': 5, 'thick': 10}[kind]
    n = {'thin': 4, 'mid': 3, 'thick': 3}[kind]
    def f(ctx):
        ctx.arc(d / 2, d / 2, d / 2, 0, 2 * math.pi)
        if on:
            rgb(ctx, 'white', .25)
        else:
            cgrad(ctx, 0, 0, d, d)
        ctx.fill()
        rgb(ctx, 'white'); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(n):
            x = d * (.3 + .4 * i / (n - 1))
            ctx.move_to(x, d * .24)
            ctx.curve_to(x - d * .08, d * .42, x + d * .08, d * .58, x, d * .76)
            ctx.stroke()
    c.cairo(f)
    return c.a


def mix_sfx(name, events, out):
    with wave.open(G1 + f'{name}_mix.wav') as wf:
        ch, sr, n = wf.getnchannels(), wf.getframerate(), wf.getnframes()
        a = np.frombuffer(wf.readframes(n), np.int16).reshape(-1, ch).astype(np.float32) / 32768
    for t, k in events:
        s = sfx(k) * .7
        i = int(t * sr); j = min(len(a), i + len(s))
        if 0 <= i < len(a):
            a[i:j] += s[:j - i, None]
    with wave.open(out, 'wb') as wf:
        wf.setnchannels(ch); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())


def run(base, fn, events, out):
    wav = G1 + 'tmp_' + out.split('/')[-1] + '.wav'
    mix_sfx(base, events, wav)
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', G1 + f'{base}_base.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-maxrate', '8M',
                            '-bufsize', '16M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out],
                           stdin=subprocess.PIPE)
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


def sheet(base, fn, times, path, scale=.22, per=7):
    ims = []
    for t in times:
        p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', G1 + f'{base}_base.mp4', '-frames:v', '1', '-f', 'rawvideo',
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


# ---- зоны ----
LOW = 1300   # верх нижней зоны (говорящая голова)
TOP = 170    # верх верхней зоны (крупный план)


def zone_y(m, t, low=LOW, top=TOP):
    """плавный переход плашки между зонами на смене типа кадра"""
    c = m.clip(t)
    cur = top if c['kind'] == 'close' else low
    tz = m.zone_change(t)
    prev_c = m.clip(tz - .01) if tz > 0 else c
    prev = top if prev_c['kind'] == 'close' else low
    if prev == cur:
        return cur
    return lerp(prev, cur, eio(prog(t, tz, .4)))
