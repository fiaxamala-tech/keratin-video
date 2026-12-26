# трек лица Кати по исходнику: центр лица (x, y) в координатах кадра 1080x1920, 4 раза в секунду, со сглаживанием
import cv2, subprocess, numpy as np, sys, json, os
sys.path.insert(0, '/home/claude/g2')
from ed3 import src
FC = cv2.CascadeClassifier('/home/claude/models/haar.xml')


def track(n, fps=4):
    cache = f'/home/claude/g2/demo/face_{n}.json'
    if os.path.exists(cache):
        return json.load(open(cache))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src(n), '-vf', f'fps={fps},scale=540:960', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], stdout=subprocess.PIPE)
    out = []; i = 0
    while True:
        b = p.stdout.read(540 * 960)
        if len(b) < 540 * 960:
            break
        g = np.frombuffer(b, np.uint8).reshape(960, 540)
        f = FC.detectMultiScale(g, 1.1, 6, minSize=(36, 36))
        f = [r for r in f if r[1] < 600]          # лицо Кати — в верхней части кадра
        if len(f):
            x, y, w, h = max(f, key=lambda r: r[2])
            out.append([i / fps, float(2 * (x + w / 2)), float(2 * (y + h / 2)), float(2 * w)])
        else:
            out.append([i / fps, None, None, None])
        i += 1
    json.dump(out, open(cache, 'w'))
    return out


def smooth(n, win=1.5):
    """функция t -> (cx, cy, w): медиана в окне, пропуски интерполируются"""
    tr = track(n)
    ts = np.array([o[0] for o in tr]); ok = np.array([o[1] is not None for o in tr])
    xs = np.array([o[1] if o[1] is not None else np.nan for o in tr], float)
    ys = np.array([o[2] if o[2] is not None else np.nan for o in tr], float)
    ws = np.array([o[3] if o[3] is not None else np.nan for o in tr], float)
    # 26.12: ложные срабатывания (платье, клиентка) — выбросы по ширине и положению относительно медианы в окне 3 с
    ok2 = ~np.isnan(xs)
    if ok2.sum() > 4:
        for i in np.where(ok2)[0]:
            lo, hi = max(0, i - 6), i + 7
            mw, mx, my = np.nanmedian(ws[lo:hi]), np.nanmedian(xs[lo:hi]), np.nanmedian(ys[lo:hi])
            if ws[i] > 1.5 * mw or abs(xs[i] - mx) > .8 * mw or abs(ys[i] - my) > 1.2 * mw:
                xs[i] = ys[i] = ws[i] = np.nan
    def med(a):
        r = np.copy(a)
        k = int(win * 4 / 2)
        for i in range(len(a)):
            s = a[max(0, i - k):i + k + 1]; s = s[~np.isnan(s)]
            r[i] = np.median(s) if len(s) else np.nan
        good = ~np.isnan(r)
        return np.interp(ts, ts[good], r[good])
    X, Y, Wd = med(xs), med(ys), med(ws)
    # второе сглаживание — скользящее среднее, чтобы кадр не дёргался
    k = 5
    ker = np.ones(k) / k
    X = np.convolve(np.pad(X, k // 2, mode='edge'), ker, 'valid'); Y = np.convolve(np.pad(Y, k // 2, mode='edge'), ker, 'valid')
    return lambda t: (float(np.interp(t, ts, X)), float(np.interp(t, ts, Y)), float(np.interp(t, ts, Wd)))


if __name__ == '__main__':
    for n in sys.argv[1:]:
        tr = track(n); miss = sum(o[1] is None for o in tr)
        print(n, len(tr), 'miss', miss)
        f = smooth(n)
        for t in range(0, int(tr[-1][0]), 8):
            print(' ', t, [round(v) for v in f(t)])
