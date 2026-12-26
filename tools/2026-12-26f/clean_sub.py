import json, sys, re
BAD = re.compile(r'^(Продолжение|следует|Субтитры|создавал|DimaTorzok|Редактор|субтитров|А\.Синецкая|Корректор|А\.Егорова)', re.I)
TAILBAD = re.compile(r'^(А|\.?Семкин|\.?Егорова|\.?Синецкая|А\s*\.\S+)$')
for g in sys.argv[1:]:
    p = f'/home/claude/g2/demo/sub_{g}.json'
    w = json.load(open(p))
    w2 = [x for x in w if not BAD.match(x['w'].strip('.,…'))]
    while w2 and TAILBAD.match(w2[-1]['w'].strip()):      # хвост титров «А .Семкин» — только в самом конце
        w2.pop()
    w3 = []
    for x in w2:                                            # «10 %» — одним словом (неразрывный пробел), чтобы «%» не начинал строку
        if x['w'].strip() in ('%', '%,', '%.') and w3 and re.search(r'\d$', w3[-1]['w']):
            w3[-1] = dict(w3[-1], w=w3[-1]['w'] + '\u00a0' + x['w'].strip(), e=x['e'])
        else:
            w3.append(x)
    w2 = w3
    json.dump(w2, open(p, 'w'), ensure_ascii=False)
    print(g, len(w) - len(w2), 'убрано')
