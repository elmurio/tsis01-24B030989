---
id: 4
date: 2026-12-06
tool: Claude (claude.ai)
model: Claude Opus 5.5
stage: debugging
---
## Prompt summary
After re-uploading style.css the deployed site still showed the old menu; find the cause and fix it.

## Exact prompt
```text
Может, я что-то делаю не так, но почему-то ничего не меняется. Я, ам, обновил страницу в "Гитхабе", получается, скачал, новый zip-файл, разархивировал его, оттуда взял папку с CSS, загрузил ее, удалил старую папку с CSS, но почему-то ничего не поменялось. Может, я что-то неправильно делаю, или, может, стоит еще раз все обновить и еще раз все скачать, еще раз все перезалить, не знаю.
```

## Complete response
TODO (author): paste the full assistant response from the chat here, unedited.

## Output used
src/index.html (?v=2 on CSS/JS links), AGENTS.md (cache-busting convention); commit ee83c41 (DEF-02).

## Problems found
TODO (author).

## Changes made
TODO (author).

## Verification sources
Author opened the deployed site in an incognito tab: the new menu appeared, which confirmed the cached-copy cause.
