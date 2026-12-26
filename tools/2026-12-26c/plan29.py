# Катя 26.12 (вечер): G29–G38 — в публикацию по той же схеме. IG пробные A/B/C 09:00/13:00/20:00 (+0/+10/+20), лидер через сутки.
# Остальные соцсети: продолжение повторов — A с 12.03 13:00, B с 12.06 13:00, C с 12.09 13:00, по 2 в день 09:00 и 13:00.
import json, datetime as dt, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open('pub17.json'))
UP = json.load(open('up29.json'))                 # upload id Postmypost → file_id получаем через status_upload
SHA = '8f3fc020464400c19e509dab66a687540b42d506'
REPO = f'https://github.com/fiaxamala-tech/keratin-video/raw/{SHA}/v/'
TAGS_VK = '#кератин #кератиновоевыпрямление #jkeratin #обучениекератин'
TAGS_YT = '#кератин #кератиновоевыпрямление #jkeratin'
T = lambda s: dt.datetime.fromisoformat(s + '+04:00')
ORDER = ['G29', 'G30', 'G31', 'G32', 'G33', 'G34', 'G35', 'G36', 'G37', 'G38']
FDATE = {'G29': '2027-01-08', 'G30': '2027-01-08', 'G31': '2027-01-09', 'G32': '2027-01-09', 'G33': '2027-01-09',
         'G34': '2027-01-10', 'G35': '2027-01-10', 'G36': '2027-01-10', 'G37': '2027-01-11', 'G38': '2027-01-11'}
SL = {}
slots = [('2027-01-08', '13:00'), ('2027-01-08', '20:00')] + [(str(dt.date(2027, 1, 9) + dt.timedelta(days=i // 3)), ['09:00', '13:00', '20:00'][i % 3]) for i in range(8)]
for g, (day, hm) in zip(ORDER, slots):
    t = f'{day}T{hm}'
    SL[g] = (t, (T(t) + dt.timedelta(days=1)).strftime('%Y-%m-%dT%H:%M'))
def parts(o):
    first, rest_ = o['cap'].split('\n', 1)
    emo = first.split()[-1] if not first.split()[-1][0].isalnum() else ''
    body = rest_.split('\n\nСохрани')[0].strip()
    tail = rest_.split('\n\n')[2].split('\n')
    jk = [l for l in tail if l.startswith('Любимый бренд')][0]
    katya = [l for l in tail if l.startswith('Катя Стриж')][0]
    return emo, rest_, body, jk, katya
G, ig = {}, []
for o in d:
    g = o['g']
    emo, rest_, body, jk, katya = parts(o)
    vers = {}
    for i, v in enumerate('ABC'):
        hook = o['hooks'][v]
        fname = f"{FDATE[g]}_{g}_{o['img']}_{v}.mp4"
        igc = f"{hook} {emo}\n{rest_}\n\n{o['tags']}"
        tg = lambda src: f"{hook} {emo}\n{body}\n\nСохраните и отправьте тому, кому это интересно 📩\n\n{jk}\nКурсы и составы: kupit-keratin.ru/bio?utm_source={src}"
        vers[v] = dict(upload=UP[g + v], file=None, url=REPO + fname, hook=hook, ig=igc, tiktok=igc,
            vk=f"{hook} {emo}\n{body}\n\n{katya}\n{jk}\nКурсы и составы Jkeratin — kupit-keratin.ru/bio?utm_source=vk\n\n{TAGS_VK}",
            yt_t=(hook + ' #shorts')[:95],
            yt=f"{body}\n\n{katya} · официальный партнёр Jkeratin\nКурсы и составы: kupit-keratin.ru/bio · все ссылки — в профиле канала\n\n{TAGS_YT}",
            ru_t=f"{hook} — Катя Стриж, Keratin.Expert"[:100],
            ru=f"{body}\n\n{katya}\nКурсы и составы Jkeratin: kupit-keratin.ru/bio?utm_source=rutube",
            tg=tg('telegram'), mx=tg('max'))
        tr = T(SL[g][0]) + dt.timedelta(minutes=10 * i)
        ig.append(dict(key=g + v, tool='create_publication', upload=UP[g + v], args=dict(
            project_id=177, post_at=tr.isoformat(), account_ids=[65937], publication_status=5,
            details=[dict(account_id=65937, publication_type=4, file_ids=['FILE'], instagram_trial_reels_graduation_strategy=1, content=igc, comment=o['com'])])))
    G[g] = dict(trial=SL[g][0] + ':00+04:00', check=SL[g][1] + ':00+04:00', com=o['com'], img=o['f'], vers=vers)
rec = []
for v, start in (('A', dt.date(2027, 3, 1)), ('B', dt.date(2027, 6, 1)), ('C', dt.date(2027, 9, 1))):
    for i, g in enumerate(ORDER, start=23):          # G5–G28 уже заняли 23 слота (до 12-го 09:00)
        x = G[g]['vers'][v]
        post_at = f"{start + dt.timedelta(days=i // 2)}T{['09:00', '13:00'][i % 2]}:00+04:00"
        det = [dict(account_id=a, publication_type=4, file_ids=['FILE'], content=x['vk'], comment=G[g]['com']) for a in (1577, 1575)]
        det += [dict(account_id=2475794, publication_type=4, file_ids=['FILE'], title=x['yt_t'], content=x['yt'], youtube_privacy_status=1),
                dict(account_id=2483202, publication_type=1, file_ids=['FILE'], title=x['ru_t'], content=x['ru']),
                dict(account_id=2481944, publication_type=1, file_ids=['FILE'], content=x['tg']),
                dict(account_id=2481920, publication_type=1, file_ids=['FILE'], content=x['mx'])]
        rec.append(dict(key=g + v, tool='create_publication', upload=UP[g + v], args=dict(
            project_id=177, post_at=post_at, account_ids=[1577, 1575, 2475794, 2483202, 2481944, 2481920], publication_status=5, details=det)))
json.dump(dict(order=ORDER, groups=G), open('sched29.json', 'w'), ensure_ascii=False, indent=0)
json.dump(ig, open('job29_ig.json', 'w'), ensure_ascii=False, indent=0)
json.dump(rec, open('job29_rec.json', 'w'), ensure_ascii=False, indent=0)
for g in ORDER: print(g, G[g]['trial'][:16], '→', G[g]['check'][:16])
print(len(ig), len(rec), rec[0]['args']['post_at'], rec[9]['args']['post_at'], rec[10]['args']['post_at'], rec[-1]['args']['post_at'])
