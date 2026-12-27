# 27.12 — G48 (замена видео) и G57 (новый ролик) в Postmypost — Катя Стриж, Keratin.Expert

Папка tools/2026-12-27b/ репозитория fiaxamala-tech/keratin-video. Не клонируй весь репозиторий (видео большие):
`git clone --depth 1 --filter=blob:limit=5m --sparse https://github.com/fiaxamala-tech/keratin-video && cd keratin-video && git sparse-checkout set tools`.
Лимит Postmypost строгий: пачки по 3 вызова, между пачками `sleep 60`; «Rate limit exceeded» — `sleep 90` и повтори. Ничего не удалять, TikTok не трогать, тексты не менять.

## 1. G48 — в ролик добавлена фраза Кати из 6248, заменить видео в 6 уже стоящих публикациях
- Загрузи 3 файла из `upload_g48.json`: `init_upload(project_id=177, url)` → `status_upload(id)` до `file_id`.
- `job_g48fix.json`: для каждого элемента подставь file_id ключа `file_key` вместо "FILE" и вызови `update_publication` с `args` (id публикации уже там).
- В `tools/2026-12-26e/fid39.json` замени G48A/B/C на новые file_id; в `tools/2026-12-26e/sched39.json` у G48 в vers A/B/C поле url замени на url из `upload_g48.json`. Сохрани оба файла через GitHub-коннектор (ветка main) — это нужно задаче «Лидер».

## 2. G57 — новый ролик (6250, «7 секунд» и One Moment)
- Загрузи 3 видео по url из `job57_ig.json` → сохрани `fid57.json` ({"G57A": file_id, …}).
- Проверь `list_publications` на 17.01.2027 — если G57 уже стоит, не дублируй.
- Выполни `job57_ig.json` (3 пробных рилс 17.01 20:00/20:10/20:20) и `job57_rec.json` (3 повтора: 26.03, 26.06, 26.09 13:00): подставь file_id вместо "FILE", `create_publication` ровно с `args`.

## 3. Итог
Сохрани `result_job57.json` ({"g48":{key:{id,status}}, "g57_ig":{…}, "g57_rec":{…}, "errors":[…]}) и `fid57.json` в эту папку. Коротко по-русски: что сделано, есть ли ошибки.
