import cv2, numpy as np, subprocess, json
SRC = '../out/g4b.mp4'
SEG = [(0, 272, (585, 1190, 150, 115)), (272, 459, (620, 1340, 95, 75)), (459, 472, (570, 1490, 95, 75)),
       (472, 679, (570, 1445, 95, 80)), (679, 976, (605, 1105, 120, 120)), (976, 1050, (615, 1145, 110, 100))]
cap = cv2.VideoCapture(SRC); fps = cap.get(5); n = int(cap.get(7))
boxes = {}
for a, b, bx in SEG:
    cap.set(cv2.CAP_PROP_POS_FRAMES, a); ok, fr = cap.read()
    tr = cv2.TrackerCSRT_create(); tr.init(fr, bx); boxes[a] = bx
    for f in range(a + 1, b):
        ok, fr = cap.read()
        if not ok: break
        ok2, r = tr.update(fr)
        boxes[f] = tuple(int(v) for v in r) if ok2 else boxes[f - 1]
json.dump(boxes, open('boxes.json', 'w'))
# сглаживание центров внутри сегмента
sm = {}
for a, b, _ in SEG:
    ks = [f for f in range(a, b) if f in boxes]
    c = np.array([[boxes[f][0] + boxes[f][2] / 2, boxes[f][1] + boxes[f][3] / 2, boxes[f][2], boxes[f][3]] for f in ks], float)
    k = 5
    cs = np.array([c[max(0, i - k):i + k + 1].mean(0) for i in range(len(c))])
    for f, v in zip(ks, cs): sm[f] = v
cap.release()
W, H = 1080, 1920
rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
                       '-i', SRC, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                       '-c:a', 'copy', '-movflags', '+faststart', 'g4b_blur.mp4'], stdin=subprocess.PIPE)
f = 0
while True:
    buf = rd.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
    if f in sm:
        cx, cy, w, h = sm[f]; w *= 1.35; h *= 1.35
        x0, y0 = int(max(975, cy - h / 2)), int(max(0, cx - w / 2))
        y0, x0 = int(max(975, cy - h / 2)), int(max(0, cx - w / 2))
        y1, x1 = int(min(H, cy + h / 2)), int(min(W, cx + w / 2))
        reg = fr[y0:y1, x0:x1]
        if reg.size:
            bl = cv2.GaussianBlur(reg, (0, 0), 14)
            m = np.zeros(reg.shape[:2], np.float32)
            cv2.ellipse(m, ((reg.shape[1] / 2, reg.shape[0] / 2), (reg.shape[1] * .9, reg.shape[0] * .9), 0), 1, -1)
            m = cv2.GaussianBlur(m, (0, 0), 8)[..., None]
            fr[y0:y1, x0:x1] = (bl * m + reg * (1 - m)).astype(np.uint8)
    wr.stdin.write(fr.tobytes()); f += 1
wr.stdin.close(); wr.wait(); print('frames', f)
