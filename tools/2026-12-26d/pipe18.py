import subprocess, time, os, glob
G2 = '/home/claude/g2/'
def logs():
    return ''.join(open(f).read() for f in glob.glob(G2 + 'b18*.log'))
def wait(pat):
    while pat not in logs():
        time.sleep(20)
for g in ['g39', 'g41', 'g42', 'g43', 'g40', 'g44', 'g45', 'g46', 'g47', 'g48']:
    wait(f'== {g}a ')
    subprocess.run(f'python3 subasr.py {g} >> s18.log 2>&1; python3 clean_sub.py {g} >> s18.log 2>&1', shell=True, cwd=G2)
    subprocess.run(f'python3 edls18.py {g}b {g}c >> b18p.log 2>&1', shell=True, cwd=G2)
    subprocess.run(f'python3 vers12.py render {g}a {g}b {g}c >> r18.log 2>&1; python3 vers12.py sheet {g}a {g}b {g}c >> r18.log 2>&1', shell=True, cwd=G2)
    print('done', g, flush=True)
print('ALL', flush=True)
