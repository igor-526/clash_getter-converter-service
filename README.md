# Clash Getter

Небольшой FastAPI-сервис для преобразования "голых" VPN-ссылок и конфигов в формат Clash node configuration.

Сервис принимает raw-конфигурацию, определяет протокол и возвращает готовую ноду в YAML или нормализованное JSON-представление.

Поддерживаемые входные форматы:

- `vless://...`
- `hysteria2://...`
- WireGuard config с секциями `[Interface]` и `[Peer]`

## Возможности

- автоматическое определение протокола;
- генерация Clash YAML для одной ноды;
- JSON-вывод нормализованной DTO-модели;
- переопределение имени ноды через API;
- CORS, Swagger title, debug mode и количество workers через переменные окружения;
- Docker Compose запуск без копирования `.env` внутрь image.

## Требования

- Python `3.14+`
- `uv`
- Docker и Docker Compose, если нужен контейнерный запуск

## Настройки

Сервис читает настройки из переменных окружения. При запуске через Docker Compose они подтягиваются из `.env`.

Пример `.env`:

```dotenv
DEBUG=false
SWAGGER_TITLE=Clash Getter
WORKERS=1
EXPOSE_APP_PORT=8000
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

Переменные:

- `DEBUG` - включает debug mode FastAPI.
- `SWAGGER_TITLE` - заголовок Swagger/OpenAPI.
- `WORKERS` - количество Uvicorn workers в Docker-запуске.
- `EXPOSE_APP_PORT` - порт на хосте для Docker Compose.
- `CORS_ALLOWED_ORIGINS` - список разрешенных origins через запятую.

## Локальный запуск

Установить зависимости:

```bash
uv sync
```

Запустить приложение:

```bash
uv run uvicorn main:app --app-dir src --host 0.0.0.0 --port 8000
```

После запуска:

- API: `http://localhost:8000/api/v1`
- Swagger UI: `http://localhost:8000/docs`
- Healthcheck: `http://localhost:8000/api/v1/health`

## Docker Compose

```bash
docker compose up --build
```

По умолчанию сервис будет доступен на порту из `EXPOSE_APP_PORT`.

## API

### Healthcheck

```http
GET /api/v1/health
```

Ответ:

```json
{"status": "ok"}
```

### Convert

```http
POST /api/v1/convert
```

Тело запроса:

```json
{
  "raw": "vless://...",
  "name": "optional custom node name",
  "out_type": "yaml"
}
```

Поля:

- `raw` - обязательная строка с исходной ссылкой или WireGuard config.
- `name` - необязательное имя ноды. Если передано, оно заменяет имя из fragment/fallback.
- `out_type` - `yaml` или `json`. Если не передано или равно `null`, используется `yaml`.

Ответ:

```json
{
  "protocol": "vless",
  "result": "- name: custom node\n  type: vless\n  ..."
}
```

Ошибки клиента возвращаются со статусом `400`:

```json
{"detail": "Unsupported protocol"}
```

Возможные сообщения:

- `Unsupported protocol`
- `Invalid VLESS link`
- `Invalid Hysteria2 link`
- `Invalid WireGuard config`
- `Invalid output type`
- `Invalid request body`

## Примеры

### VLESS to YAML

```bash
curl -X POST http://localhost:8000/api/v1/convert \
  -H 'Content-Type: application/json' \
  -d '{
    "raw": "vless://9c1d7e30-4f2a-48ab-9f16-3b6e58d4a2c9@mistral-edge-482.test:443?encryption=none&flow=xtls-rprx-vision&fp=chrome&pbk=Qx7mN9rV2sP4tY8uA6wB1cD3eF5gH7jK9lM0nP2qR4s&security=reality&sid=a7f3c91d8b024e6a&sni=assets-lumen-917.test&type=tcp#QA%20-%20Staging%20-%20VLESS-alpha",
    "name": "custom vless",
    "out_type": "yaml"
  }'
```

Пример `result`:

```yaml
- name: custom vless
  type: vless
  server: mistral-edge-482.test
  port: 443
  flow: xtls-rprx-vision
  uuid: 9c1d7e30-4f2a-48ab-9f16-3b6e58d4a2c9
  network: tcp
  udp: true
  tls: true
  servername: assets-lumen-917.test
  reality-opts:
    public-key: Qx7mN9rV2sP4tY8uA6wB1cD3eF5gH7jK9lM0nP2qR4s
    short-id: a7f3c91d8b024e6a
  client-fingerprint: chrome
```

### WireGuard to JSON

```bash
curl -X POST http://localhost:8000/api/v1/convert \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "custom wireguard",
    "out_type": "json",
    "raw": "[Interface]\nPrivateKey = k9Jd4mQ2sV7xN0pL6rT8yA3bC5eF1hG4iK6mN8qP0s=\nAddress = 10.89.47.12/32,fd86:1a2b:3c4d::12/128\nDNS = 1.1.1.1,8.8.8.8\n\n[Peer]\nPublicKey = p3Lw8nR5vK1sQ9xD4zF6gH2jM7cB0tY8uA5eC1rN6k=\nPresharedKey = r8Tq2vM5nB7xC1zL4pH9sW3dF6gJ0kA2yE5uI7oP9m=\nEndpoint = 198.51.100.74:51873\nAllowedIPs = 0.0.0.0/0,::/0"
  }'
```

## Разработка

Форматирование:

```bash
uv run black src tests
uv run isort src tests
```

Типизация:

```bash
uv run mypy src
```

Тесты:

```bash
uv run pytest
```

Полная локальная проверка:

```bash
uv run black --check src tests
uv run isort --check-only src tests
uv run mypy src
uv run pytest
```
