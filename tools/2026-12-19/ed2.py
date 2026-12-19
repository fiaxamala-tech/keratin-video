# Основа ролика v2: любые исходники, сплит с перебивкой из другого видео, фото-финал,
# защита от «полуслов» на стыках, своя музыка на 5–7 %.
import json, subprocess, wave, numpy as np, cv2, functools, os

W, H, FPS, SR = 1080, 1920, 30, 48000
UP = '/mnt/user-data/uploads/'
G1, G2 = '/home/claude/g1/', '/home/claude/g2/'


@functools.lru_cache(None)
def src(n):
    for f in os.listdir(UP):
        if f.endswith(f'IMG_{n}.MOV'):
            return UP + f
    if os.path.exists(G1 + f'src_{n}.MOV'):
        return os.path.realpath(G1 + f'src_{n}.MOV')
    raise FileNotFoundError(n)


@functools.lru_cache(None)
def tr(n):
    return json.load(open(G1 + f'tr_{n}.json'))


def allwords(n):
    return [w for s in tr(n) for w in s['words']]


@functools.lru_cache(None)
def load_voice(n):
    with wave.open(G1 + f'v{n}.wav') as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


@functools.lru_cache(None)
def dbtrack(n):
    x = load_voice(n)
    hop = 480
    r = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, 'same')[::hop] + 1e-12)
    return 20 * np.log10(r)


def bounds(n, a0, a1):
    """Границы, за которые нельзя выходить: середина паузы до первого слова клипа и после последнего.
    Так хвост чужого слова (полслова) никогда не попадает в клип."""
    ws = allwords(n)
    db = dbtrack(n)
    inside = [w for w in ws if a0 - .12 <= w['s'] < a1 - .05]
    lo, hi = 0, len(db) - 1
    if inside:
        fs, le = inside[0]['s'], inside[-1]['e']
        prev = [w for w in ws if w['s'] < fs - .02]
        nxt = [w for w in ws if w['s'] > inside[-1]['s'] + .02]
        if prev:
            i0, i1 = int(min(prev[-1]['s'] + .1, fs - .05) * 100), int(fs * 100) + 3
            if i1 > i0:
                lo = i0 + int(np.argmin(db[i0:i1]))
        if nxt:
            i0, i1 = int((le - .1) * 100), int(max(nxt[0]['s'], le - .05) * 100) + 3
            if i1 > i0:
                hi = i0 + int(np.argmin(db[i0:i1]))
    return lo, hi


THR = {'6189': -47.}


def split_pauses(n, a0, a1, thr=None, gap=.24, pad=.06, ext=.9):
    thr = THR.get(n, -36.) if thr is None else thr
    db = dbtrack(n)
    loud = db > thr
    lo, hi = bounds(n, a0, a1)
    i0, i1 = int(a0 * 100), int(a1 * 100)
    j = max(i0 - 10, lo)
    while j < i1 and not loud[j]:
        j += 1
    st = max(lo, j - int(pad * 100))
    k = i1 - 15
    while k < i1 + int(ext * 100) and k < hi and loud[k:k + 15].any():
        k += 1
    en = min(hi, k + int(pad * 100))
    rs, cur, sil = [], st, 0
    for q in range(st + int(pad * 100), en - int(pad * 100)):
        if not loud[q]:
            sil += 1
        else:
            if sil >= gap * 100:
                rs.append((cur / 100, (q - sil + int(pad * 100)) / 100))
                cur = q - int(pad * 100)
            sil = 0
    rs.append((cur / 100, en / 100))
    return [(a, b) for a, b in rs if b - a > .2]


@functools.lru_cache(None)
def broll(n, t0, dur, y0, x0=0, zoom=1.0, h=960):
    """кадры перебивки для низа сплита: хранятся сжатыми (jpg), проигрываются туда-обратно"""
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(t0), '-i', src(n), '-t', str(dur), '-r', str(FPS), '-vf', f'scale={W}:{H}',
                           '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    out, sz = [], W * H * 3
    while True:
        b = pr.stdout.read(sz)
        if len(b) < sz:
            break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        if zoom != 1:
            cw, ch = int(W / zoom), int(h / zoom)
            f = cv2.resize(f[y0:y0 + ch, x0:x0 + cw], (W, h), interpolation=cv2.INTER_LINEAR)
        else:
            f = f[y0:y0 + h]
        out.append(cv2.imencode('.jpg', np.ascontiguousarray(f), [cv2.IMWRITE_JPEG_QUALITY, 93])[1])
    pr.wait()
    return out


def broll_frame(fr, k):
    L = len(fr)
    k = k % (2 * L - 2)
    if k >= L:
        k = 2 * L - 2 - k
    return cv2.imdecode(fr[k], cv2.IMREAD_COLOR)


@functools.lru_cache(None)
def photo(path):
    im = cv2.imread(path)
    h, w = im.shape[:2]
    s = max(W / w, H / h)
    im = cv2.resize(im, (int(w * s + .5), int(h * s + .5)), interpolation=cv2.INTER_AREA)
    y0, x0 = (im.shape[0] - H) // 2, (im.shape[1] - W) // 2
    return im[y0:y0 + H, x0:x0 + W]


def zoomf(f, z, cx, cy):
    if z == 1:
        return f
    cw, ch = W / z, H / z
    x0 = min(max(0, cx - cw / 2), W - cw); y0 = min(max(0, cy - ch / 2), H - ch)
    M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
    return cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR)


def music_track(path):
    with wave.open(path) as w:
        ch = w.getnchannels()
        m = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(np.float32).mean(1) / 32768
    return m / (np.abs(m).max() + 1e-6)


def build(edl, name, music=G1 + 'music58.wav', mgain=.065, ogain=.4, zooms=(1.0, 1.22), top_y=300, cx=480, cy=880):
    """edl: dict(kind='talk'|'close'|'split'|'photo'|'still', tag, a=(src,a0,a1)|None, dur, v=(src,t),
       bot=(src,t0,dur,y0[,x0,zoom]), img=path, z, split=True/False)"""
    clips, t, zi, last_end = [], 0., 0, {}
    for c in edl:
        if c.get('a'):
            n, a0, a1 = c['a']
            rs = clip_parts(n, a0, a1) if not c.get('exact') else [(a0, a1)]
            if c.get('hard'):
                rs = [(max(rs[0][0], a0), rs[0][1])] + rs[1:]
            if c.get('hard_end'):
                rs = [(a, min(b, a1)) for a, b in rs if a < a1 - .2]
            if not c.get('split', True):
                rs = [(rs[0][0], rs[-1][1])]
            used = last_end.setdefault(n, [])
            keep = []
            for a, b in rs:
                for u0, u1 in used:
                    if a < u1 and b > u0:   # пересечение с уже использованным куском того же исходника
                        if a >= u0 - .01:
                            a = u1 + .01
                        else:
                            b = u0 - .01
                if b - a > .25:
                    keep.append((a, b))
            rs = keep
        else:
            rs = [(None, None)]
        voff = 0.
        for (s, e) in rs:
            dur = (e - s) if s is not None else c['dur']
            nf = max(1, round(dur * FPS)); d = nf / FPS
            if c.get('v'):
                vs, vt = c['v'][0], c['v'][1] + voff
            elif c.get('a'):
                vs, vt = c['a'][0], s
            else:
                vs, vt = None, 0
            z = c.get('z')
            if z is None:
                z = zooms[zi % len(zooms)] if c['kind'] in ('talk',) else 1.0
                if c['kind'] == 'talk':
                    zi += 1
            clips.append(dict(kind=c['kind'], tag=c.get('tag', ''), vsrc=vs, vt=vt, a=(c['a'][0], s, s + d) if s is not None else None,
                              t0=t, t1=t + d, nf=nf, z=z, bot=c.get('bot'), img=c.get('img'), cx=c.get('cx', cx), cy=c.get('cy', cy),
                              kb=c.get('kb', (1.0, 1.08)), tz=c.get('tz'), by=c.get('by', 620), topb=c.get('topb'), bz=c.get('bz')))
            t += d; voff += d
            if s is not None:
                last_end[c['a'][0]].append((s, s + d))
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', G2 + f'{name}_base.mp4'], stdin=subprocess.PIPE)
    for c in clips:
        if c['kind'] == 'photo':
            im = photo(c['img'])
            for fi in range(c['nf']):
                p = fi / max(1, c['nf'] - 1)
                z = c['kb'][0] + (c['kb'][1] - c['kb'][0]) * p
                enc.stdin.write(np.ascontiguousarray(zoomf(im, z, W / 2, H * .45)).tobytes())
            continue
        if c['kind'] == 'closeloop':
            act = broll(*c['bot'])
            for fi in range(c['nf']):
                enc.stdin.write(np.ascontiguousarray(broll_frame(act, int(round(c['t0'] * FPS + fi)))).tobytes())
            continue
        pr_ = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f"{c['vt']:.3f}", '-i', src(c['vsrc']), '-frames:v', str(c['nf']), '-r', str(FPS),
                                '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)

        def _frames(pr_=pr_, nf=c['nf']):
            last = None
            for _ in range(nf):
                b = pr_.stdout.read(W * H * 3)
                if len(b) == W * H * 3:
                    last = np.frombuffer(b, np.uint8).reshape(H, W, 3)
                yield last
            pr_.stdout.close(); pr_.wait()
        fr = _frames()
        act = broll(*c['bot']) if c['kind'] in ('split', 'closeloop') else None
        topa = broll(*c['topb']) if c['kind'] == 'splitrev' else None
        for fi, f in enumerate(fr):
            k = int(round(c['t0'] * FPS + fi))
            if c['kind'] == 'closeloop':
                f = broll_frame(act, k)
            elif c['kind'] == 'dual':
                # сверху — Катя (кроп кадра), снизу — крупно руки из ТОГО ЖЕ кадра, синхронно
                z_, cx_, cy_, ty_ = c['tz']; z2, cx2, cy2, by2 = c['bz']
                f = np.vstack([zoomf(f, z_, cx_, cy_)[ty_:ty_ + 960], zoomf(f, z2, cx2, cy2)[by2:by2 + 960]])
            elif c['kind'] == 'splitrev':
                # сверху — Катя из другого (немого) видео, снизу — работа из этого же видео, синхронно с голосом
                f = np.vstack([broll_frame(topa, k), f[c['by']:c['by'] + 960]])
            elif act is not None:
                if c.get('tz'):
                    z_, cx_, cy_, ty_ = c['tz']
                    f = zoomf(f, z_, cx_, cy_)
                    f = np.vstack([f[ty_:ty_ + 960], broll_frame(act, k)])
                else:
                    f = np.vstack([f[top_y:top_y + 960], broll_frame(act, k)])
            else:
                f = zoomf(f, c['z'], c['cx'], c['cy'])
            enc.stdin.write(np.ascontiguousarray(f).tobytes())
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
    # ---- слова на таймлайне ----
    tw = []
    for c in clips:
        if not c['a']:
            continue
        n, s, e = c['a']
        for w in allwords(n):
            mid = (w['s'] + w['e']) / 2
            if s - .15 <= mid < e:
                tw.append(dict(w=w['w'].strip(), s=round(c['t0'] + max(0, w['s'] - s), 3), e=round(c['t0'] + min(e, w['e']) - s, 3)))
    meta = dict(dur=t, clips=clips, words=tw)
    json.dump(meta, open(G2 + f'{name}_meta.json', 'w'), ensure_ascii=False, indent=1)
    return meta


def show(m):
    print('dur', round(m['dur'], 2))
    for c in m['clips']:
        ws = [w['w'] for w in m['words'] if c['t0'] - .001 <= w['s'] < c['t1'] - .01]
        a = c['a']
        print(f"{c['t0']:6.2f}-{c['t1']:6.2f} {c['kind']:5} {c['tag']:7} {'' if not a else f'{a[1]:.2f}-{a[2]:.2f}'} | {' '.join(ws)}")


# ---- проверка краёв: короткий кусок в начале/конце клипа переслушивается распознаванием.
# Если там не первое/последнее слово клипа (а хвост чужого слова, вздох, «э») — кусок выкидывается.
EDGE = G2 + 'edges.json'
_EC = json.load(open(EDGE)) if os.path.exists(EDGE) else {}


def _norm(s):
    import re
    return re.sub(r'[^а-яёa-z]', '', s.lower())


def clip_parts(n, a0, a1):
    rs = split_pauses(n, a0, a1)
    out = []
    for i, (s, e) in enumerate(rs):
        k = f'{n}:{s:.2f}:{e:.2f}'
        if _EC.get(k) is False:
            continue
        out.append((s, e))
    return out or rs


def edge_check(edls):
    import difflib
    from faster_whisper import WhisperModel
    m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=2)
    for edl in edls:
        for c in edl:
            if not c.get('a'):
                continue
            n, a0, a1 = c['a']
            rs = split_pauses(n, a0, a1)
            inside = [w for w in allwords(n) if a0 - .12 <= w['s'] < a1 - .05]
            if not inside:
                continue
            for idx, exp in [(0, inside[0]['w']), (len(rs) - 1, inside[-1]['w'])]:
                s, e = rs[idx]
                k = f'{n}:{s:.2f}:{e:.2f}'
                if k in _EC or e - s > .75 or len(rs) == 1:
                    continue
                x = load_voice(n)[int((s - .05) * SR):int((e + .05) * SR)]
                x = x[::3]  # 48k -> 16k
                segs, _ = m.transcribe(x, language='ru', beam_size=5, vad_filter=False, condition_on_previous_text=False)
                txt = ' '.join(sg.text for sg in segs)
                a, b = _norm(txt), _norm(exp)
                r = difflib.SequenceMatcher(None, a, b).ratio() if a and b else 0
                ok = r >= .5 or (len(b) > 0 and b in a)
                _EC[k] = bool(ok)
                print(f'{k} ожидалось «{exp.strip()}» услышано «{txt.strip()}» -> {"ok" if ok else "ВЫКИНУТЬ"}', flush=True)
    json.dump(_EC, open(EDGE, 'w'), ensure_ascii=False, indent=1)
