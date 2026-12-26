import json,sys
n=sys.argv[1]; a=float(sys.argv[2]) if len(sys.argv)>2 else 0; b=float(sys.argv[3]) if len(sys.argv)>3 else 1e9
d=json.load(open(f'/home/claude/g1/tr_{n}.json'))
out=[]
for s in d:
    for w in s['words']:
        if a<=w['s']<=b: out.append(f"{w['w'].strip()}[{w['s']:.2f}-{w['e']:.2f}]")
print(' '.join(out))
