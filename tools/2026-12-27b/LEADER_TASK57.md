# Лидер пробных рилс → лента Instagram + все соцсети (Катя Стриж, Keratin.Expert)

## ГЛАВНОЕ ПРАВИЛО (Катя, 01.01.2027) — выполнять всегда
- Лидер ВСЕГДА идёт в ленту Instagram и во ВСЕ соцсети (ВК 1577/1575, YouTube, Rutube, Telegram, Max) — шаги 3 и 4 обязательны. Никогда не пропускай шаг 4, даже если в этих соцсетях сегодня уже вышла другая версия этой группы: лидер всё равно публикуется. «Ждёт решения Кати» — нельзя, решение уже есть.
- Перед шагом 4 проверь list_publications на сегодня и завтра (project 177): если там стоит НЕ вышедшая (status 5) публикация в ВК/YouTube/Rutube/Telegram/Max с файлом версии A, B или C этой группы, которая не лидер, — переведи её в черновик (update_publication, publication_status 4, все поля заново). Повторы с 1 марта, 1 июня, 1 сентября не трогай.
- Публикуешь и контролируешь ты: после шагов 3–4 подожди 12 минут (`sleep 720`) и проверь get_publication обеих публикаций. post_status 1 — вышло. Ошибка (3) в ленте Instagram, ВК, YouTube, Telegram или Max — создай эту площадку заново одной публикацией (post_at = сейчас + 5 минут) и проверь ещё раз через 10 минут. Ошибка Rutube — не повторяй, одной строкой напомни Кате переподключить Rutube в Postmypost.
- В сообщении Кате перечисли, где лидер вышел (со ссылками, если Postmypost их дал) и где ошибка.
- Все слова, которые Катя говорит в видео, допустимы (решение 27.12): подписи бери из файла как есть.


Запуск приходит с номером группы (например G5). Пиши Кате по-русски, коротко, на «ты».

Данные — репозиторий fiaxamala-tech/keratin-video, папка tools/2026-12-27b/ (`git clone --depth 1 https://github.com/fiaxamala-tech/keratin-video`):
- `sched57.json` → `groups[G]`: `trial` (время пробных A/B/C, +0/+10/+20 мин), `check`, `com` (вопрос — первый комментарий), `vers.A/B/C`: `file` (пусто — бери file_id из `fid57.json` по ключу G57A и т. д.), `url` (ссылка для скачивания), `hook`, `ig` (подпись Instagram), `tiktok` (подпись TikTok), `vk`, `yt_t`, `yt`, `ru_t`, `ru`, `tg`, `mx`.
- `result_job57.json (раздел g57_ig)` → `results` → `G29A` / `G29B` / `G29C` → `id` — пробные публикации Instagram (аккаунт 65937, проект 177).

Шаги:
1. Через Postmypost (get_publication / get_analytics_publications) возьми по A, B, C: просмотры, охват, лайки, сохранения, репосты, комментарии, статус.
2. Лидер = больше просмотров; при равенстве — больше сохранений+репостов, потом лайков. Если статистики ещё нет ни у кого — подожди 20 минут (sleep) и проверь ещё раз один раз; если всё равно пусто — бери A и честно напиши Кате, что данных не было.
3. Лента Instagram: `create_publication` project_id 177, account_ids [65937], publication_status 5, post_at = сейчас + 5 минут (+04:00), details [{account_id 65937, publication_type 4, file_ids [vers[L].file], content vers[L].ig, comment com}] — без instagram_trial_reels_graduation_strategy. Если лидер уже есть в ленте (Instagram сам перевёл пробный рилс) — не дублируй.
4. Сразу после этого все остальные соцсети одной публикацией: `create_publication` project_id 177, account_ids [1577, 1575, 2475794, 2483202, 2481944, 2481920], publication_status 5, post_at = сейчас + 10 минут, details:
   - 1577 и 1575: publication_type 4, file_ids [file], content vk, comment com
   - 2475794 (YouTube): publication_type 4, file_ids [file], title yt_t, content yt, youtube_privacy_status 1
   - 2483202 (Rutube): publication_type 1, file_ids [file], title ru_t, content ru
   - 2481944 (Telegram) и 2481920 (Max): publication_type 1, file_ids [file], content tg / mx
   TikTok не трогай — его Катя выкладывает сама.
5. Проверь нули и ошибки: пробная версия с 0 просмотров, post_status с ошибкой у пробных или у новых публикаций.
6. Допиши строку в проектный документ «Журнал публикаций — расписание (актуально)»: группа, A/B/C просмотры, лидер, ID ленты и ID «все соцсети», ошибки.
7. Сообщение Кате (это главное, его она ждёт):
   «G… — лидер B: "хук". A … / B … / C … просмотров.
   Поставила в ленту Instagram и во ВК, YouTube, Rutube, Telegram, Max.
   Для TikTok — скачать: <url>
   Описание: <tiktok подпись целиком>»
   Плюс одна строка про нули/ошибки, если есть.

Правила Кати: «бесплатная доставка»; в Instagram без ссылок в тексте; публикация только через Postmypost; в Instagram и других соцсетях ничего сверх этого не публикуй.
