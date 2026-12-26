# Подписи и хуки G54 (монтаж 26.12, ночь). Расписание — по команде Кати; по умолчанию продолжение схемы 26.12 (09:00 / 13:00 / 20:00, проверка через сутки).
import json, sys
sys.argv = sys.argv[:1]
sys.path.insert(0, '/home/claude/g2')
import vers12
from pub13 import TAGS, KATYA, JK, JK_CHEAP, WBL, COURSE, hook

G = [
    ('G54', '6214', '6214+6215', 'Как я ускоряю кератин ⚡',
     'Мои правила скорости в кератиновом выпрямлении. Не мою волосы шампунем перед процедурой — почему, я рассказала в отдельном видео. '
     'Быстро наношу состав по своей авторской технологии. Работаю своей авторской техникой проводки утюгом — очень рекомендую её освоить. '
     'И не наношу маску: вместо неё — спрей Jkeratin «7 секунд». Он такой же питательный, как маска, даёт потрясающее качество волос, '
     'особенно при регулярном применении, и не отнимает ваше время. Подробнее обо всём — во всех моих видео.',
     'А как вы ускоряете процедуру? 👇'),
]
out = []
for (g, img, f, title, body, com) in G:
    k = g.lower()
    sp = vers12.SP[k]
    courses = [m for m in sp['mean'] if m in COURSE]
    jk = JK_CHEAP if 'jk_cheap' in sp['mean'] else JK
    gi = int(g[1:])
    tail = [KATYA[1 if gi % 2 == 0 else 2], jk, WBL] + [COURSE[c] for c in courses]
    cap = f'{title}\n{body}\n\nСохрани и отправь тому, кому это интересно 📩\n\n' + '\n'.join(tail)
    out.append(dict(g=g, img=img, f=f, cap=cap, tiktok=cap + '\n\n' + TAGS, com=com, tags=TAGS,
                    hooks={v.upper(): hook(k, v) for v in 'abc'}))
json.dump(out, open('/home/claude/g2/pub20.json', 'w'), ensure_ascii=False, indent=1)
for o in out:
    print(o['g'], o['hooks'])
