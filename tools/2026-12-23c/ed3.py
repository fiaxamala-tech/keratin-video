# Основа ролика v3 (с 21.12, правила Кати):
#  • перебивка снизу — отдельная дорожка BT: кадры идут ТОЛЬКО вперёд, без реверса; кончился план — следующий план;
#  • речь собирается из точных кусков (слова/фразы), повторы вырезаются заранее;
#  • виды: 'split' (сверху Катя из этого кадра, снизу BT), 'dual' (сверху Катя, снизу крупно руки из того же кадра),
#    'full' (кадр целиком), 'fullbt' (дорожка BT на весь экран, напр. результат), без подставной «немой» Кати.
import sys
sys.path.insert(0, '/home/claude/g2')
from ed2 import *


class BT:
    """дорожка перебивок: список планов (src, t0, dur, y0[, x0, zoom, h]); проигрывается только вперёд"""
    def __init__(s, shots, name=''):
        s.shots, s.i, s.k, s.cur, s.name, s.used = list(shots), -1, 0, [], name, []

    def _next(s):
        s.i += 1
        if s.i >= len(s.shots):
            raise RuntimeError(f'BT {s.name}: кончились планы — добавьте ещё')
        sh = s.shots[s.i]
        n, t0, dur, y0 = sh[:4]
        x0 = sh[4] if len(sh) > 4 else 0
        z = sh[5] if len(sh) > 5 else 1.0
        h = sh[6] if len(sh) > 6 else 960
        s.cur, s.k = broll(n, t0, dur, y0, x0, z, h), 0
        s.used.append(sh)

    def frame(s):
        while s.k >= len(s.cur):
            s._next()
        f = cv2.imdecode(s.cur[s.k], cv2.IMREAD_COLOR)
        s.k += 1
        return f


def pieces(n, a0, a1, exact=False, gap=.18, pad=.05, thr=None):
    """exact: только внутри [a0, a1] — паузы длиннее gap вырезаются, края подрезаются по тишине"""
    if not exact:
        return clip_parts(n, a0, a1)
    db = dbtrack(n); thr = THR.get(n, -36.) if thr is None else thr
    i0, i1 = int(round(a0 * 100)), int(round(a1 * 100))
    loud = db[i0:i1] > thr
    if not loud.any():
        return [(a0, a1)]
    idx = np.where(loud)[0]
    st, en = idx[0], idx[-1] + 1
    rs, cur, q = [], st, st
    while q < en:
        if not loud[q]:
            r = q
            while r < en and not loud[r]:
                r += 1
            if (r - q) / 100 >= gap:
                rs.append((cur, q)); cur = r
            q = r
        else:
            q += 1
    rs.append((cur, en))
    p = int(pad * 100)
    out = [(max(a0, (i0 + a - p) / 100), min(a1, (i0 + b + p) / 100)) for a, b in rs]
    return [(a, b) for a, b in out if b - a > .15]


_FT = {}
# Катя 25.12: речь текстом — над головой Кати, поэтому лицо в верхней половине ниже и чуть мельче
TOPFW, TOPFY, TOPSHIFT = 280, 580, 250


def cropres(f, z, cx, y0):
    """вырез шириной W/z и высотой 960/z (левый верх по cx и y0) → 1080x960"""
    w, h = W / z, 960 / z
    x0 = min(max(0, cx - w / 2), W - w); y0 = min(max(0, y0), H - h)
    M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    return cv2.warpAffine(f, M, (W, 960), flags=cv2.INTER_LINEAR)


def trk_halves(f, c, k):
    """двойной кадр по треку лица: сверху лицо Кати (ширина лица → fw px, центр лица на высоте fy),
    снизу её руки/флаконы: от fy+bdy·u, высота bh·u, сдвиг по x bdx·u (u — ширина лица в исходнике)"""
    from facetrack import smooth
    n = c['vsrc']
    if n not in _FT:
        _FT[n] = smooth(n)
    tr = c['trk']; t = c['vt'] + k / FPS
    fx, fy, _w = _FT[n](t); u = c['_u']
    zt = min(max(min(tr.get('fw', 330), TOPFW) / u, 1.0), 2.2)
    top = cropres(f, zt, fx + tr.get('dxt', 0) * u, fy - max(tr.get('fy', 330), TOPFY) / zt)
    if c['kind'] == 'tsplit':
        return top, None
    zb = 960 / (tr.get('bh', 3.0) * u)
    bx = tr['bx'] if 'bx' in tr else fx + tr.get('bdx', 0) * u          # bx/by — неподвижный низ (абсолютные координаты)
    by = tr['by'] if 'by' in tr else fy + tr.get('bdy', .6) * u
    bot = cropres(f, zb, bx, by)
    return top, bot


def build3(edl, name, music, mgain=.065, ogain=.4):
    """edl: dict(kind, tag, a=(src,a0,a1) | dur=..., exact, tz=(z,cx,cy,ty), bz=(z,cx,cy,by), bt=BT, z/cx/cy для full)"""
    clips, t = [], 0.
    for c in edl:
        if c.get('a'):
            n, a0, a1 = c['a']
            rs = pieces(n, a0, a1, c.get('exact'), thr=c.get('thr'), pad=c.get('pad', .05))
        else:
            rs = [(None, None)]
        for s, e in rs:
            dur = (e - s) if s is not None else c['dur']
            nf = max(1, round(dur * FPS)); d = nf / FPS
            clips.append(dict(kind=c['kind'], tag=c.get('tag', ''), vsrc=c['a'][0] if c.get('a') else None, vt=s,
                              a=(c['a'][0], s, s + d) if s is not None else None, t0=t, t1=t + d, nf=nf,
                              tz=c.get('tz'), bz=c.get('bz'), z=c.get('z', 1.0), cx=c.get('cx', 540), cy=c.get('cy', 960),
                              _bt=c.get('bt'), trk=c.get('trk')))
            t += d
    for c in clips:
        if c.get('trk'):
            from facetrack import smooth
            if c['vsrc'] not in _FT:
                _FT[c['vsrc']] = smooth(c['vsrc'])
            ws = [_FT[c['vsrc']](c['vt'] + i * .25)[2] for i in range(int((c['t1'] - c['t0']) * 4) + 1)]
            c['_u'] = float(np.median(ws)) if c['trk'].get('u') is None else c['trk']['u']
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', G2 + f'{name}_base.mp4'], stdin=subprocess.PIPE)
    for c in clips:
        bt = c['_bt']
        if c['kind'] == 'fullbt':
            for _ in range(c['nf']):
                enc.stdin.write(np.ascontiguousarray(bt.frame()).tobytes())
            continue
        pr_ = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f"{c['vt']:.3f}", '-i', src(c['vsrc']), '-frames:v', str(c['nf']), '-r', str(FPS),
                                '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        last = None
        for _ in range(c['nf']):
            b = pr_.stdout.read(W * H * 3)
            if len(b) == W * H * 3:
                last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
            f = last
            if c['kind'] in ('tdual', 'tsplit'):
                top, bot = trk_halves(f, c, _ + 0)
                f = np.vstack([top, bot if c['kind'] == 'tdual' else bt.frame()])
            elif c['kind'] == 'dual':
                z_, cx_, cy_, ty_ = c['tz']; z2, cx2, cy2, by2 = c['bz']
                ty_ = max(0, ty_ - TOPSHIFT)
                f = np.vstack([zoomf(f, z_, cx_, cy_)[ty_:ty_ + 960], zoomf(f, z2, cx2, cy2)[by2:by2 + 960]])
            elif c['kind'] == 'split':
                z_, cx_, cy_, ty_ = c['tz']
                ty_ = max(0, ty_ - TOPSHIFT)
                f = np.vstack([zoomf(f, z_, cx_, cy_)[ty_:ty_ + 960], bt.frame()])
            else:
                f = zoomf(f, c['z'], c['cx'], c['cy'])
            enc.stdin.write(np.ascontiguousarray(f).tobytes())
        pr_.stdout.close(); pr_.wait()
    enc.stdin.close(); enc.wait()
    # ---- звук ----
    total = int(round(t * SR))
    out = np.zeros(total, np.float32)
    for c in clips:
        if not c['a']:
            continue
        n, s, e = c['a']
        seg = load_voice(n)[int(s * SR):int(s * SR) + int(round((c['t1'] - c['t0']) * SR))].copy()
        f = int(.012 * SR)
        seg[:f] *= np.linspace(0, 1, f); seg[-f:] *= np.linspace(1, 0, f)
        i = int(round(c['t0'] * SR))
        out[i:i + len(seg)] += seg[:total - i]
    raw = G2 + f'{name}_voice_raw.wav'
    with wave.open(raw, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af',
                    'highpass=f=80,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-15:TP=-1.5:LRA=7',
                    '-ar', str(SR), '-ac', '1', G2 + f'{name}_voice.wav'], check=True)
    with wave.open(G2 + f'{name}_voice.wav') as w:
        v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    v = np.pad(v, (0, max(0, total - len(v))))[:total]
    m = music_track(music)
    while len(m) < total:
        m = np.concatenate([m, m])
    m = m[:total] * .5
    g = np.full(total, mgain, np.float32)
    for c in clips:
        if not c['a']:
            g[int(c['t0'] * SR):int(c['t1'] * SR)] = ogain
    k = int(.25 * SR); g = np.convolve(g, np.ones(k) / k, 'same')
    g[:int(.05 * SR)] = mgain
    fo = int(1.0 * SR); g[-fo:] *= np.linspace(1, 0, fo)
    mix = np.clip(v * .95 + m * g, -1, 1)
    with wave.open(G2 + f'{name}_mix.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.repeat(mix[:, None], 2, 1) * 32767).astype(np.int16).tobytes())
    tw = []
    for c in clips:
        if not c['a']:
            continue
        n, s, e = c['a']
        for w in allwords(n):
            mid = (w['s'] + w['e']) / 2
            if s - .15 <= mid < e:
                tw.append(dict(w=w['w'].strip(), s=round(c['t0'] + max(0, w['s'] - s), 3), e=round(c['t0'] + min(e, w['e']) - s, 3)))
    for c in clips:
        c.pop('_bt', None)
    meta = dict(dur=t, clips=clips, words=tw)
    json.dump(meta, open(G2 + f'{name}_meta.json', 'w'), ensure_ascii=False, indent=1)
    return meta


def asr_check(path):
    """распознаёт готовый ролик и ищет повторы (одинаковые 3+ слова подряд)"""
    import re
    from faster_whisper import WhisperModel
    m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=2)
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True)
    x = np.frombuffer(p.stdout, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(x, language='ru', beam_size=5, vad_filter=True)
    txt = ' '.join(s.text.strip() for s in segs)
    ws = [re.sub(r'[^а-яёa-z0-9+]', '', w.lower()) for w in txt.split()]
    ws = [w for w in ws if w]
    rep = set()
    for k in (3, 4, 5):
        seen = {}
        for i in range(len(ws) - k + 1):
            g = ' '.join(ws[i:i + k])
            if g in seen and i - seen[g] >= k:
                rep.add(g)
            seen.setdefault(g, i)
    return txt, sorted(rep)
