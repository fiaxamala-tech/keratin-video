# Нарезка сториз ≤10 с по границам смысловых кусков (без обрыва фразы)
import json, subprocess, sys
G2 = '/home/claude/g2/'
def cut(name, speed, prefix):
    m = json.load(open(G2 + f'{name}_meta.json'))
    cl = m['clips']; pieces = []; a = cl[0]['t0']; last = a
    for c in cl:
        if c['t1'] - a > 10.0 and last > a:
            pieces.append((a, last)); a = last
        last = c['t1']
    pieces.append((a, last))
    out = []
    for i, (s, e) in enumerate(pieces, 1):
        s2, e2 = s / speed, e / speed
        f = f'{G2}stories/{prefix}_{i:02d}.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{s2:.3f}', '-i', G2 + f'out/{name}.mp4', '-t', f'{e2 - s2:.3f}',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', f], check=True)
        out.append((f, round(e2 - s2, 1)))
    return out
import os; os.makedirs(G2 + 'stories', exist_ok=True)
for name, sp, pre in [('g1a', 1.0, '2026-12-17_G1_6180'), ('g2a', 1.03, '2026-12-17_G2_6183')]:
    for f, d in cut(name, sp, pre): print(f, d)
