import json, sys, re
BAD = re.compile(r'^(Продолжение|следует|Субтитры|создавал|DimaTorzok|Редактор|субтитров|А\.Синецкая|Корректор|А\.Егорова)', re.I)
for g in sys.argv[1:]:
    p = f'/home/claude/g2/demo/sub_{g}.json'
    w = json.load(open(p))
    w2 = [x for x in w if not BAD.match(x['w'].strip('.,…'))]
    json.dump(w2, open(p, 'w'), ensure_ascii=False)
    print(g, len(w) - len(w2), 'убрано')
