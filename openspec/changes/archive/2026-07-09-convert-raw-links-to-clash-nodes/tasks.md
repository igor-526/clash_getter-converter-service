## 1. Подготовка проекта и зависимостей

- [x] 1.1 Проверить текущий `pyproject.toml`: он минимальный, а `dependencies` пустой.
- [x] 1.2 Проверить актуальную стабильную версию Python 3.14.x перед реализацией и закрепить её через `uv`/файл окружения проекта.
- [x] 1.3 Добавить runtime-зависимости через `uv add`: FastAPI, ASGI server для запуска приложения и YAML library для рендеринга.
- [x] 1.4 Добавить dev-зависимости через `uv add --dev`: pytest, pytest-asyncio, httpx, black, isort и mypy.
- [x] 1.5 Зафиксировать изменения `pyproject.toml` и lock-файла `uv`.

## 2. Каркас сервиса

- [x] 2.1 Создать структуру пакета сервиса конвертера по `docs/backend_base_architecture.md`.
- [x] 2.2 Добавить entrypoint FastAPI app, регистрацию API routers и префикс `/api/v1`.
- [x] 2.3 Добавить централизованную обработку `ClientError`, возвращающую HTTP 400 с `{"detail": "..."}`.
- [x] 2.4 Добавить централизованную обработку FastAPI request validation, чтобы некорректные публичные API-запросы возвращали HTTP 400 вместо 422.
- [x] 2.5 Добавить `GET /api/v1/health`, возвращающий `{"status": "ok"}` с HTTP 200.

## 3. DTO и доменные модели

- [x] 3.1 Определить `ConvertInDto` с nullable `name`, nullable/defaulted `out_type` и обязательным `raw`.
- [x] 3.2 Определить `ConvertOutDto` с обнаруженным `protocol` и строковым `result`.
- [x] 3.3 Определить нормализованные Node DTO/entity модели для VLESS, Hysteria2 и WireGuard.
- [x] 3.4 Реализовать общее разрешение имени: явное имя из запроса, затем имя из ссылки, затем детерминированное fallback-значение.
- [x] 3.5 Добавить валидацию `out_type` на уровне сервиса для `yaml` и `json` с возвратом `ClientError`.

## 4. Парсеры

- [x] 4.1 Реализовать определение протокола для `vless://`, `hysteria2://` и текста WireGuard config.
- [x] 4.2 Реализовать парсинг VLESS URI в нормализованную VLESS node model.
- [x] 4.3 Реализовать парсинг Hysteria2 URI в нормализованную Hysteria2 node model.
- [x] 4.4 Реализовать парсинг WireGuard `[Interface]` и `[Peer]` config в нормализованную WireGuard node model.
- [x] 4.5 Мапить неподдерживаемый ввод в `ClientError("Unsupported protocol")`.
- [x] 4.6 Мапить некорректный поддерживаемый ввод в требуемые протокол-специфичные сообщения `ClientError`.

## 5. Рендереры и service flow

- [x] 5.1 Реализовать YAML-рендерер, который отдаёт Clash-compatible node snippets по документированным примерам.
- [x] 5.2 Реализовать JSON-рендерер, который отдаёт строку с JSON-текстом из нормализованной ноды.
- [x] 5.3 Реализовать `ConvertService`: определить протокол, распарсить сырой ввод, нормализовать имя, отрендерить нужный выход и вернуть `ConvertOutDto`.
- [x] 5.4 Добавить DI factory для `ConvertService` и оставить route handlers без бизнес-логики.

## 6. API-интеграция

- [x] 6.1 Добавить route `POST /api/v1/convert`, принимающий `ConvertInDto` и возвращающий `ConvertOutDto`.
- [x] 6.2 Убедиться, что null или отсутствующий `out_type` по умолчанию даёт YAML.
- [x] 6.3 Убедиться, что успешные ответы конвертации являются JSON envelope с `protocol` и строковым `result`.
- [x] 6.4 Убедиться, что сервис не вводит auth, database, repository, SQLAlchemy model или migration dependency.

## 7. Тесты и проверка

- [x] 7.1 Добавить unit-тесты для VLESS, Hysteria2 и WireGuard-парсеров на примерах из `docs/vpn_links_examples.md`.
- [x] 7.2 Добавить unit-тесты для YAML и JSON-рендереров.
- [x] 7.3 Добавить unit-тесты для `ConvertService`: успешные сценарии, fallback имени, default `out_type` и случаи `ClientError`.
- [x] 7.4 Добавить API-тесты успешных ответов `/api/v1/convert` для каждого поддерживаемого протокола.
- [x] 7.5 Добавить API-тесты для неподдерживаемого протокола, некорректного поддерживаемого ввода, невалидного типа выхода и некорректного тела запроса с HTTP 400.
- [x] 7.6 Добавить API-тест для `/api/v1/health`, возвращающего HTTP 200 и `{"status": "ok"}`.
- [x] 7.7 Запустить форматирование, type checking и релевантный набор тестов, заданный tooling сервиса.
