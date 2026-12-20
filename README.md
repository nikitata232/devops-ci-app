# devops-ci-app

Учебное приложение Flask. Запрос к `/` возвращает имя и версию службы, а `/health` проверяет её доступность.

## Локальная проверка

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r app/requirements.txt -r requirements-dev.txt
python -m pylint app --score=no
python -m pytest -q
```

GitHub Actions проверяет приложение и запускает контейнер на ARM64.
Для коммитов main проверенный образ публикуется в GHCR с тегами полного SHA и latest.
