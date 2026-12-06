# Как запустить бота?

### Установка утилиты uv

pip:

```
pip install uv
```

pipx:

```
pipx install uv
```

### Установка зависимостей

```
uv sync
```

### .env

Поменяйте значения в /bot/.env на свои

### Запуск бота

Запусти бота через

1) uv

```
uv run bot/main.py
```

2) python

```
python bot/main.py   
```

#### Примечание: Запускай бота из корня проекта.

### Запуск через Docker Compose

Убедись, что в `/bot/.env` указаны свои значения, затем собери и запусти контейнер:

```
docker compose up -d --build
```

Файл `/bot/.env` монтируется в контейнер только для чтения и не попадает в образ.
Логи бота:

```
docker compose logs -f bot
```

Остановить бота:

```
docker compose down
```
