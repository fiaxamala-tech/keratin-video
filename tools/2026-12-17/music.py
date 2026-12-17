# Три разные фоновые подложки (свои, без авторских прав): разный темп, тональность, тембр.
import numpy as np, wave
SR = 48000


def note(m):
    return 440 * 2 ** ((m - 69) / 12)


def env(n, a, r):
    e = np.ones(n, np.float32)
    ia, ir = int(a * SR), int(r * SR)
    e[:ia] = np.linspace(0, 1, ia)
    e[-ir:] *= np.linspace(1, 0, ir)
    return e


def lp(x, k):
    y = np.zeros_like(x); a = 0.
    # однополюсный фильтр (векторно через cumsum приближение невозможно — используем свёртку)
    ker = np.exp(-np.arange(k) / (k / 4)); ker /= ker.sum()
    return np.convolve(x, ker, 'same')


def track(bpm, root, prog, kind, sec=62, seed=0):
    rng = np.random.default_rng(seed)
    n = int(sec * SR)
    out = np.zeros(n, np.float32)
    beat = 60 / bpm
    bar = beat * 4
    t = np.arange(int(bar * SR)) / SR
    for i in range(int(sec / bar) + 1):
        ch = prog[i % len(prog)]
        s0 = int(i * bar * SR)
        seg = np.zeros(len(t), np.float32)
        for m in ch:
            f = note(root + m)
            if kind == 'pad':
                w = sum(np.sin(2 * np.pi * f * (1 + d) * t) for d in (-.004, 0, .004)) / 3
            elif kind == 'keys':
                w = np.sin(2 * np.pi * f * t) * np.exp(-t * 1.2) + .3 * np.sin(4 * np.pi * f * t) * np.exp(-t * 3)
            else:
                w = np.sin(2 * np.pi * f * t) * .8
            seg += w.astype(np.float32)
        seg *= env(len(t), .4 if kind == 'pad' else .01, .3)
        # бас
        fb = note(root + ch[0] - 12)
        seg += .6 * np.sin(2 * np.pi * fb * t).astype(np.float32) * env(len(t), .02, .2)
        # арпеджио / пульс
        for k in range(8 if kind != 'pad' else 4):
            ts = int(k * bar / (8 if kind != 'pad' else 4) * SR)
            m = ch[k % len(ch)] + 12
            L = int(.35 * SR)
            tt = np.arange(L) / SR
            pl = np.sin(2 * np.pi * note(root + m) * tt) * np.exp(-tt * (9 if kind != 'pad' else 5)) * (.45 if kind == 'pluck' else .25)
            seg[ts:ts + L] += pl[:len(seg) - ts].astype(np.float32)
        if kind != 'pad':
            for k in range(4):
                ts = int(k * beat * SR); L = int(.18 * SR); tt = np.arange(L) / SR
                kick = np.sin(2 * np.pi * (55 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 18) * .9
                seg[ts:ts + L] += kick[:len(seg) - ts].astype(np.float32)
                hs = int((k + .5) * beat * SR); hl = int(.05 * SR)
                hat = rng.standard_normal(hl) * np.exp(-np.arange(hl) / (hl / 5)) * .12
                hat = hat - np.convolve(hat, np.ones(6) / 6, 'same')
                seg[hs:hs + hl] += hat[:max(0, len(seg) - hs)].astype(np.float32)
        e = min(n, s0 + len(seg))
        out[s0:e] += seg[:e - s0]
    out = lp(out, 12 if kind == 'pad' else 6)
    out /= np.abs(out).max() + 1e-6
    out *= env(n, .5, 1.5)
    return out


T = {
    'm1': track(92, 57, [[0, 3, 7], [-4, 0, 3], [-9, -5, -2], [-2, 2, 5]], 'keys', seed=1),     # ля-минор, мягкие клавиши + бит
    'm2': track(104, 62, [[0, 4, 7], [-3, 0, 4], [-7, -3, 0], [-5, -1, 2]], 'pluck', seed=2),  # ре-мажор, щипки, бодрее
    'm3': track(76, 60, [[0, 4, 7, 11], [-3, 0, 4, 7], [5, 9, 12], [7, 11, 14]], 'pad', seed=3),  # до-мажор, воздушный пэд
}
for k, x in T.items():
    with wave.open(f'/home/claude/g2/{k}.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * .9 * 32767).astype(np.int16).tobytes())
    print(k, len(x) / SR)
