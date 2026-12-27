# 27.12 — замена видео в уже стоящих публикациях (Катя Стриж, Keratin.Expert)

Катя 27.12: «Все слова, которые я произношу в видео, допустимы» — 14 групп перемонтированы с её вырезанными мыслями
(G15, G18, G19, G20, G22, G24, G32, G36, G37, G46, G47, G48, G51, G52). Публикации уже стоят в Postmypost (пробные Instagram 04–16.01 и повторы
март/июнь/сентябрь) — в них нужно заменить только видео. Тексты, даты, аккаунты не менять.

Папка: tools/2026-12-27/ репозитория fiaxamala-tech/keratin-video. Видео в репозитории большие — не клонируй весь репозиторий:
`git clone --depth 1 --filter=blob:limit=5m --sparse https://github.com/fiaxamala-tech/keratin-video && cd keratin-video && git sparse-checkout set tools`.

0. **Загрузка 42 файлов.** Если в папке уже есть `fid27.json` со всеми 42 ключами — пропусти. Иначе для каждого элемента `upload27.json`:
   Postmypost `init_upload(project_id=177, url=...)` → `status_upload(id)` до `file_id` (если «processing» — подожди 2 минуты, до 5 раз).
   Лимит строгий: пачки по 3 вызова, между пачками `sleep 60`; «Rate limit exceeded» — `sleep 90` и повтори тот же вызов.
   Сохрани `fid27.json` ({"G15A": file_id, …}) в эту папку.
1. Запусти `python3 tools/2026-12-27/fix27.py a39e33047dd4e5926a35be236db6aef030db5dc1`. Он создаст `job_fix27.json` (84 вызова `update_publication`)
   и обновит file_id и ссылки в `tools/2026-12-26/sched27.json`, `tools/2026-12-26c|e|f/fid*.json` и `sched*.json` (для задачи «Лидер»).
   Сохрани все изменённые файлы в репозиторий через GitHub-коннектор (create_or_update_file, ветка main) — сначала fid/sched, это важно для «Лидера».
2. Выполни `job_fix27.json` по порядку: `update_publication` РОВНО с аргументами из `args` (там уже id публикации и новый file_id),
   пачки по 3, `sleep 60` между пачками. Ошибка — повтори один раз, снова ошибка — запиши и иди дальше. Не дублируй: если есть
   `result_job_fix27.json`, ключи со статусом OK пропусти.
3. Проверь 5 случайных публикаций `get_publication`: в files стоит новый file_id, текст и время не изменились.
4. Сохрани `result_job_fix27.json` ({"job","total","ok","errors","results":{key:{id,status}}}) в эту папку.
5. Коротко по-русски: сколько заменено, есть ли ошибки.

Ничего не удалять, ничего нового не публиковать, TikTok не трогать.
