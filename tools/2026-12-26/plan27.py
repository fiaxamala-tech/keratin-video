# Катя 26.12: новое расписание. IG — пробные A/B/C по таблице, лидер через 6/12/17→сдвиг/24 ч; лидер сразу в ленту IG + все соцсети.
# Остальные соцсети: все A с 01.03, B с 01.06, C с 01.09, по 2 в день 09:00 и 13:00.
import json, datetime as dt
d = json.load(open('pub13.json')) + json.load(open('pub16.json'))
F = {**json.load(open('fid25.json')), **json.load(open('fid26.json'))}
IDS = json.load(open('pmp_ids.json'))
SHA = 'd198f697be221f49f9fa8021396f147f1ef793c3'
REPO = f'https://github.com/fiaxamala-tech/keratin-video/raw/{SHA}/v/'
TAGS_VK = '#кератин #кератиновоевыпрямление #jkeratin #обучениекератин'
TAGS_YT = '#кератин #кератиновоевыпрямление #jkeratin'
T = lambda s: dt.datetime.fromisoformat(s + '+04:00')
SL = {  # группа: (пробные, проверка лидера)
 'G5': ('2027-01-01T08:00', '2027-01-01T14:00'), 'G6': ('2027-01-01T12:00', '2027-01-01T18:00'),
 'G7': ('2027-01-01T16:00', '2027-01-01T22:00'), 'G8': ('2027-01-01T20:00', '2027-01-02T08:00'),
 'G9': ('2027-01-02T09:00', '2027-01-02T15:00'), 'G10': ('2027-01-02T13:00', '2027-01-02T19:00'),
 'G11': ('2027-01-02T20:00', '2027-01-03T08:00'), 'G12': ('2027-01-03T09:00', '2027-01-03T21:00'),
 'G13': ('2027-01-03T13:00', '2027-01-04T08:00'), 'G14': ('2027-01-03T20:00', '2027-01-04T20:00')}
rest = ['G15','G16','G17','G18','G19','G20','G22','G23','G24','G25','G26','G27','G28']
day = dt.date(2027,1,4)
for i,g in enumerate(rest):
    t = f"{day + dt.timedelta(days=i//3)}T{['09:00','13:00','20:00'][i%3]}"
    SL[g] = (t, (T(t)+dt.timedelta(days=1)).strftime('%Y-%m-%dT%H:%M'))
def parts(o):
    first, rest_ = o['cap'].split('\n', 1)
    emo = first.split()[-1] if not first.split()[-1][0].isalnum() else ''
    body = rest_.split('\n\nСохрани')[0].strip()
    tail = rest_.split('\n\n')[2].split('\n')
    jk = [l for l in tail if l.startswith('Любимый бренд')][0]
    katya = [l for l in tail if l.startswith('Катя Стриж')][0]
    return emo, rest_, body, jk, katya
G = {}; ig = []; order = []
for o in d:
    g = o['g']; order.append(g)
    emo, rest_, body, jk, katya = parts(o)
    vers = {}
    for i, v in enumerate('ABC'):
        hook = o['hooks'][v]
        igc = f"{hook} {emo}\n{rest_}\n\n{o['tags']}"
        tg = lambda src: f"{hook} {emo}\n{body}\n\nСохраните и отправьте тому, кому это интересно 📩\n\n{jk}\nКурсы и составы: kupit-keratin.ru/bio?utm_source={src}"
        vers[v] = dict(file=F[g+v], url=REPO + o['files'][v], hook=hook, ig=igc, tiktok=igc,
            vk=f"{hook} {emo}\n{body}\n\n{katya}\n{jk}\nКурсы и составы Jkeratin — kupit-keratin.ru/bio?utm_source=vk\n\n{TAGS_VK}",
            yt_t=(hook + ' #shorts')[:95],
            yt=f"{body}\n\n{katya} · официальный партнёр Jkeratin\nКурсы и составы: kupit-keratin.ru/bio · все ссылки — в профиле канала\n\n{TAGS_YT}",
            ru_t=f"{hook} — Катя Стриж, Keratin.Expert"[:100],
            ru=f"{body}\n\n{katya}\nКурсы и составы Jkeratin: kupit-keratin.ru/bio?utm_source=rutube",
            tg=tg('telegram'), mx=tg('max'))
        tr = T(SL[g][0]) + dt.timedelta(minutes=10*i)
        ig.append(dict(k=g+v, id=IDS[g][i], post_at=tr.isoformat(), file=F[g+v], content=igc, comment=o['com']))
    G[g] = dict(trial=SL[g][0]+':00+04:00', check=SL[g][1]+':00+04:00', com=o['com'], img=o['f'], vers=vers)
# повторы во всех соцсетях кроме IG
rec = []
for v, start in (('A', dt.date(2027,3,1)), ('B', dt.date(2027,6,1)), ('C', dt.date(2027,9,1))):
    for i, g in enumerate(order):
        rec.append(dict(g=g, v=v, post_at=f"{start + dt.timedelta(days=i//2)}T{['09:00','13:00'][i%2]}:00+04:00"))
json.dump(dict(order=order, groups=G), open('sched27.json','w'), ensure_ascii=False, indent=0)
json.dump(ig, open('ig27.json','w'), ensure_ascii=False, indent=0)
json.dump(rec, open('rec27.json','w'), ensure_ascii=False, indent=0)
for g in order: print(g, G[g]['trial'][:16], '→', G[g]['check'][:16])
print(rec[0], rec[22], rec[23], rec[-1])
# сверка с plan26 (A)
p26 = {o['g']:o for o in json.load(open('plan26.json'))}
for g in order:
    for k in ('vk','yt','yt_t','ru','ru_t','tg','mx'): assert p26[g][k]==G[g]['vers']['A'][k], (g,k)
ig26 = {o['k']:o['content'] for o in json.load(open('ig26.json'))}
for o in ig:
    if o['k'] in ig26: assert ig26[o['k']]==o['content'], o['k']
print('ok')
