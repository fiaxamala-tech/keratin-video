# распознаём речь готового монтажа (дорожка голоса сборки) — слова с таймингом для субтитров
import sys, json, wave, numpy as np
sys.path.insert(0, '/home/claude/g2')
from faster_whisper import WhisperModel
import scipy.signal as ss
G2 = '/home/claude/g2/'
PROMPT = 'Кератин Jkeratin, составы Shine, Afro, Fix, Пластика, активаторы Extra Gloss, Keratin Aid, S+S, реконструкция Hair Repair, Keratin.Expert, утюжок, прядь.'
m = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=2)
for g in sys.argv[1:]:
    with wave.open(G2 + f'n{g}a_voice.wav') as wf:
        sr, ch, n = wf.getframerate(), wf.getnchannels(), wf.getnframes()
        a = np.frombuffer(wf.readframes(n), np.int16).reshape(-1, ch).mean(1).astype(np.float32) / 32768
    a = ss.resample_poly(a, 16000, sr).astype(np.float32)
    pk = np.abs(a).max() or 1
    r, _ = m.transcribe(a * min(4, .9 / pk), language='ru', word_timestamps=True, vad_filter=False, initial_prompt=PROMPT)
    ws = [dict(w=w.word.strip(), s=round(w.start, 2), e=round(w.end, 2)) for s in r for w in s.words]
    json.dump(ws, open(G2 + f'demo/sub_{g}.json', 'w'), ensure_ascii=False)
    print(g, ' '.join(w['w'] for w in ws), flush=True)
