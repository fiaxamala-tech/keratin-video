# Нестандартные 5-секундные рилс «Если ты видишь это видео в 2027…» — 3 версии для пробных.
# Мелкий текст не успевают прочитать → пересматривают (петля). Сверху Jkeratin, снизу Keratin.Expert,
# в конце всплывает «Подписывайся на самого надёжного поставщика кератина».
import sys, subprocess, wave
sys.path.insert(0, '/home/claude/g2')
from kit import *
from ed2 import src, music_track

DUR = 5.0
N = int(DUR * FPS)


def frames(spec):
    """spec: [(n, t0, dur, zoom, cx, cy)]"""
    out = []
    for n, t0, d, z, cx, cy in spec:
        p = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t0), '-i', src(n), '-t', str(d), '-r', str(FPS), '-vf', f'scale={W}:{H}',
                            '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True)
        fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3)
        for i, f in enumerate(fr):
            zz = z + .04 * i / len(fr)      # лёгкий наезд
            cw, ch = W / zz, H / zz
            x0 = min(max(0, cx - cw / 2), W - cw); y0 = min(max(0, cy - ch / 2), H - ch)
            M = np.float32([[zz, 0, -x0 * zz], [0, zz, -y0 * zz]])
            out.append(cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR))
    while len(out) < N:
        out.append(out[-1])
    return out[:N]


VIG = None


def vignette(fr):
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H * .5) / (H * .55)) ** 2)
        VIG = np.clip(1 - .55 * np.clip(r - .35, 0, 1), .45, 1)[..., None]
    band = np.ones((H, 1, 1), np.float32)
    band[620:1240] = .72   # затемнение под текстом
    k = cv2.GaussianBlur(band, (1, 201), 60).reshape(H, 1, 1)
    return np.clip(fr.astype(np.float32) * VIG * k, 0, 255).astype(np.uint8)


@functools.lru_cache(None)
def wordmark(txt, size, style):
    w = int(twidth(txt, size, 'ExtraBold', 2) + 56)
    h = int(size * 1.9)
    c = Canvas(w, h)
    if style == 'grad':
        c.cairo(lambda x: (rr(x, 0, 0, w, h, h / 2), cgrad(x, 0, 0, w, h), x.fill()))
        c.text(txt, 28, (h - size * 1.25) / 2, size, 'ExtraBold', color=C['white'], sp=2)
    else:
        c.cairo(lambda x: (rr(x, 0, 0, w, h, h / 2), rgb(x, 'ink', .88), x.fill()))
        c.text(txt, 28, (h - size * 1.25) / 2, size, 'ExtraBold', color=C['white'], sp=2)
    return c.a


@functools.lru_cache(None)
def small(txt, size=40, weight='SemiBold', color='white'):
    lines = wrap(txt, size, weight, 860)
    lh = int(size * 1.3)
    c = Canvas(940, lh * len(lines) + 10)
    for i, l in enumerate(lines):
        c.text(l, (940 - twidth(l, size, weight)) / 2, i * lh, size, weight, color=C[color])
    sh, pad = c.shadow(blur=10, op=.7, dy=2)
    return sh.a, pad


@functools.lru_cache(None)
def big2027():
    c = Canvas(900, 300)
    t = '2027'
    c.text(t, (900 - twidth(t, 250, 'Black')) / 2, 0, 250, 'Black', img='grad')
    sh, pad = c.shadow(blur=18, op=.55, dy=6)
    return sh.a, pad


@functools.lru_cache(None)
def subscribe():
    w, h = 960, 200
    c = Canvas(w, h)
    c.cairo(lambda x: (rr(x, 0, 0, w, h, 40), rgb(x, 'white', .97), x.fill()))
    c.over(grad_circle(120, icon='plus'), 34, 40)
    c.text('Подписывайся на самого', 180, 36, 46, 'ExtraBold', color=C['ink'])
    c.text('надёжного поставщика кератина', 180, 100, 40, 'Bold', color=C['deep'])
    return c.a


V = {
    'n1': dict(spec=[('6179', 0.0, 5.0, 1.12, 420, 820)], pre='Если ты видишь это видео в', post='твоя карьера взлетит вверх 🚀'.replace(' 🚀', ''),
               tiny='Keratin.Expert поможет тебе в этом', speed=1.0, grade='warm', music='m2'),
    'n2': dict(spec=[('6253', 30.0, 5.0, 1.05, 540, 1000)], pre='Если ты смотришь это видео, в',
               post='ты научишься новым техникам, которые принесут тебе много денег', tiny='Keratin.Expert поможет тебе в этом',
               speed=1.0, grade='fresh', music='m1'),
    'n3': dict(spec=[('6179', 0.2, 2.2, 1.18, 420, 800), ('6253', 39.0, 2.8, 1.08, 560, 1000)], pre='Если ты смотришь это видео, в',
               post='в твоей карьере будет классный взлёт', tiny='А мы поможем · Keratin.Expert', speed=1.0, grade='cool', music='m3'),
}


def make(k):
    v = V[k]
    fr_all = frames(v['spec'])
    top = wordmark('Jkeratin', 40, 'grad')
    bot = wordmark('Keratin.Expert', 40, 'ink')
    pre, pp = small(v['pre'], 42)
    post, qp = small(v['post'], 42, 'Bold')
    tiny, tp = small(v['tiny'], 28, 'SemiBold', 'aqual')
    y27, yp = big2027()
    sub = subscribe()
    out = G2 + f'out/{k}.mp4'
    # звук: музыка без голоса, громко, с затуханием (петля)
    m = music_track(G2 + v['music'] + '.wav')
    n = int(DUR * SR)
    off = {'m1': 4.0, 'm2': 2.0, 'm3': 6.0}[v['music']]
    a = m[int(off * SR):int(off * SR) + n] * .55
    f = int(.08 * SR); a[:f] *= np.linspace(0, 1, f); a[-int(.3 * SR):] *= np.linspace(1, 0, int(.3 * SR))
    s = sfx('pop') * .5; i0 = int(3.35 * SR); a[i0:i0 + len(s)] += s[:n - i0]
    wav = G2 + f'tmp_{k}.wav'
    with wave.open(wav, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.repeat(np.clip(a, -1, 1)[:, None], 2, 1) * 32767).astype(np.int16).tobytes())
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-i', wav, '-map', '0:v', '-map', '1:a', '-vf', GRADES[v['grade']], '-c:v', 'libx264', '-preset', 'veryfast',
                            '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out],
                           stdin=subprocess.PIPE)
    for i in range(N):
        t = i / FPS
        fr = vignette(fr_all[i])
        blit(fr, top, W / 2 - top.shape[1] / 2, 150, 1)
        blit(fr, bot, W / 2 - bot.shape[1] / 2, 1470, 1)
        # текст виден сразу (обложка), уходит к плашке
        al = 1 - clamp(prog(t, 3.3, .3)) * .65
        blit(fr, pre, W / 2 - pre.shape[1] / 2, 640 - pp, al)
        s = 1 + .03 * math.sin(t * 4)
        blit(fr, y27, W / 2, 790 + y27.shape[0] / 2 - yp, al, s, anchor=(.5, .5))
        blit(fr, post, W / 2 - post.shape[1] / 2, 1040 - qp, al)
        blit(fr, tiny, W / 2 - tiny.shape[1] / 2, 1040 + post.shape[0] - 2 * qp + 14 - tp, al)
        pi = prog(t, 3.35, .35)
        if pi > 0:
            sc = eback(pi, 1.6)
            blit(fr, sub, W / 2, 1270, clamp(pi * 3), max(.01, sc), anchor=(.5, .5))
            shine(fr, W / 2 - 480, 1170, 960, 200, 40, prog(t, 3.9, .6), .45)
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait()
    print(k, out)


if __name__ == '__main__':
    for k in sys.argv[1:]:
        make(k)
