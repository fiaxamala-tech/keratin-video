import json,sys
for n in sys.argv[1:]:
    d=json.load(open(f'/home/claude/g1/tr_{n}.json'))
    print('=====',n)
    for s in d: print(f"{s['s']:6.2f}-{s['e']:6.2f} {s['text']}")
