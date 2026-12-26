# очередь: распознать голос сборки → почистить → отрендерить A/B/C → лист кадров
import subprocess, time, os, re
G2 = '/home/claude/g2/'
def logs():
    t = ''
    for f in ['b17a.log', 'b17c.log', 'b17d.log']:
        if os.path.exists(G2 + f):
            t += open(G2 + f).read()
    return t
def wait(pat):
    while pat not in logs():
        time.sleep(15)
while subprocess.run(['pgrep', '-f', 'vers12.py render g29'], capture_output=True).stdout:
    time.sleep(15)
for g in ['g30', 'g31', 'g32', 'g33', 'g34', 'g35', 'g36', 'g37', 'g38']:
    if not os.path.exists(G2 + f'demo/sub_{g}.json'):
        wait(f'== {g}a ')
        subprocess.run(f'python3 subasr.py {g} >> s17.log 2>&1; python3 clean_sub.py {g} >> s17.log 2>&1', shell=True, cwd=G2)
    wait(f'== {g}c ')
    subprocess.run(f'python3 vers12.py render {g}a {g}b {g}c >> r17b.log 2>&1; python3 vers12.py sheet {g}a {g}b {g}c >> r17b.log 2>&1', shell=True, cwd=G2)
    print('done', g, flush=True)
