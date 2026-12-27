# 27.12 Катя: «Все слова, которые я произношу, допустимы» — вернула вырезанные мысли в G15–G52; новые файлы → заменить file_id в уже стоящих публикациях
# (пробные Instagram и повторы A/B/C), в sched27/fid29/fid39/fid49 и ссылки на скачивание.
import json, sys, os
T = '/home/claude/kv/tools/'
SHA = sys.argv[1]
FID = json.load(open('fid27.json'))                      # 'G15A' → новый file_id
REPO = f'https://github.com/fiaxamala-tech/keratin-video/raw/{SHA}/v/'
FN = {g: f for f in os.listdir('/home/claude/kv/v') for g in [f.split('_')[1]] if f.endswith('.mp4')}
FILES = {}
for f in sorted(os.listdir('/home/claude/kv/v')):
    p = f[:-4].split('_')
    if len(p) == 4:
        FILES[p[1] + p[3]] = f                               # последний по дате — актуальный
GROUPS = ['G15', 'G18', 'G19', 'G20', 'G22', 'G24', 'G32', 'G36', 'G37', 'G46', 'G47', 'G48', 'G51', 'G52']
SRC = [  # (файл задания, файл результата или None, когда id уже в args)
    ('2026-12-26/job_ig_retime.json', '2026-12-26/result_job_ig_retime.json'), ('2026-12-26/job_xp_A_march.json', '2026-12-26/result_job_xp_A_march.json'),
    ('2026-12-26/job_xp_B_june.json', '2026-12-26/result_job_xp_B_june.json'), ('2026-12-26/job_xp_C_sept.json', '2026-12-26/result_job_xp_C_sept.json'),
    ('2026-12-26c/job29_ig.json', '2026-12-26c/result_job29_ig.json'), ('2026-12-26c/job29_rec.json', '2026-12-26c/result_job29_rec.json'),
    ('2026-12-26e/job39_ig.json', '2026-12-26e/result_job39_ig.json'), ('2026-12-26e/job39_rec.json', '2026-12-26e/result_job39_rec.json'),
    ('2026-12-26f/job49_ig.json', '2026-12-26f/result_job49_ig.json'), ('2026-12-26f/job49_rec.json', '2026-12-26f/result_job49_rec.json')]
job = []
for jf, rf in SRC:
    res = json.load(open(T + rf))['results'] if rf else {}
    for x in json.load(open(T + jf)):
        k = x['key']
        if k[:3] not in GROUPS:
            continue
        a = {kk: vv for kk, vv in x['args'].items() if kk != 'project_id'}
        if 'id' not in a:
            a = dict(id=res[k]['id'], **a)
        for d in a['details']:
            d['file_ids'] = [FID[k]]
        kind = 'ig' if a['account_ids'] == [65937] else 'rec'
        job.append(dict(key=f'{k}_{kind}', tool='update_publication', args=a))
json.dump(job, open('job_fix27.json', 'w'), ensure_ascii=False, indent=1)
print(len(job), 'обновлений;', sorted({j['key'][:3] for j in job}))
if 'dry' in sys.argv:
    sys.exit()
# file_id и ссылки для задачи «Лидер»
s27 = json.load(open(T + '2026-12-26/sched27.json'))
for g in GROUPS:
    if g in s27['groups']:
        for v in 'ABC':
            s27['groups'][g]['vers'][v]['file'] = FID[g + v]
            s27['groups'][g]['vers'][v]['url'] = REPO + FILES[g + v]
json.dump(s27, open(T + '2026-12-26/sched27.json', 'w'), ensure_ascii=False, indent=1)
for d, fidf, sch in [('2026-12-26c', 'fid29.json', 'sched29.json'), ('2026-12-26e', 'fid39.json', 'sched39.json'), ('2026-12-26f', 'fid49.json', 'sched49.json')]:
    fd = json.load(open(T + d + '/' + fidf)); sc = json.load(open(T + d + '/' + sch))
    for g in GROUPS:
        if g in sc['groups']:
            for v in 'ABC':
                fd[g + v] = FID[g + v]
                sc['groups'][g]['vers'][v]['url'] = REPO + FILES[g + v]
    json.dump(fd, open(T + d + '/' + fidf, 'w'), ensure_ascii=False, indent=1)
    json.dump(sc, open(T + d + '/' + sch, 'w'), ensure_ascii=False, indent=1)
print('sched/fid обновлены')
