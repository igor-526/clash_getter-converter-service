## Purpose

Конвертация сырых VPN-ссылок и WireGuard-конфигов в нормализованные ноды и Clash-compatible YAML/JSON output.

## Requirements

### Requirement: API конвертации принимает сырой ввод ноды

Система SHALL предоставлять `POST /api/v1/convert`, принимающий JSON body с nullable `name`, nullable или отсутствующим `out_type`, и обязательным `raw`.

#### Scenario: Запрос конвертации с явным именем

- **WHEN** клиент отправляет `name`, `out_type` и `raw` в `/api/v1/convert`
- **THEN** система использует переданный `name` как имя отрендеренной ноды

#### Scenario: Запрос конвертации без типа выхода

- **WHEN** клиент отправляет валидный сырой ввод без `out_type` или с `out_type` равным null
- **THEN** система считает запрошенным типом выхода `yaml`

### Requirement: Конвертация использует нормализованную модель ноды

Система MUST парсить поддерживаемый сырой ввод во внутренний нормализованный Node DTO до рендеринга YAML или JSON-вывода.

#### Scenario: Renderer получает нормализованные данные ноды

- **WHEN** поддерживаемый сырой ввод конвертируется
- **THEN** рендеринг выполняется из нормализованных полей ноды, а не напрямую из строки сырого ввода

### Requirement: VLESS-ссылки конвертируются

Система SHALL поддерживать VLESS URI inputs, начинающиеся с `vless://`, и рендерить Clash-compatible VLESS node output.

#### Scenario: Конвертация валидной VLESS-ссылки

- **WHEN** клиент отправляет валидную VLESS-ссылку в `/api/v1/convert`
- **THEN** статус ответа равен 200, а тело ответа содержит `protocol` равный `vless` и строковый `result`

#### Scenario: Отклонение невалидной VLESS-ссылки

- **WHEN** клиент отправляет некорректную VLESS-ссылку в `/api/v1/convert`
- **THEN** статус ответа равен 400, а тело ответа содержит `detail` равный `Invalid VLESS link`

### Requirement: Hysteria2-ссылки конвертируются

Система SHALL поддерживать Hysteria2 URI inputs, начинающиеся с `hysteria2://`, и рендерить Clash-compatible Hysteria2 node output.

#### Scenario: Конвертация валидной Hysteria2-ссылки

- **WHEN** клиент отправляет валидную Hysteria2-ссылку в `/api/v1/convert`
- **THEN** статус ответа равен 200, а тело ответа содержит `protocol` равный `hysteria2` и строковый `result`

#### Scenario: Отклонение невалидной Hysteria2-ссылки

- **WHEN** клиент отправляет некорректную Hysteria2-ссылку в `/api/v1/convert`
- **THEN** статус ответа равен 400, а тело ответа содержит `detail` равный `Invalid Hysteria2 link`

### Requirement: WireGuard-конфиги конвертируются

Система SHALL поддерживать текст WireGuard config с секциями `[Interface]` и `[Peer]` и рендерить Clash-compatible WireGuard node output.

#### Scenario: Конвертация валидного WireGuard config

- **WHEN** клиент отправляет валидный WireGuard config в `/api/v1/convert`
- **THEN** статус ответа равен 200, а тело ответа содержит `protocol` равный `wireguard` и строковый `result`

#### Scenario: Отклонение невалидного WireGuard config

- **WHEN** клиент отправляет некорректный WireGuard config в `/api/v1/convert`
- **THEN** статус ответа равен 400, а тело ответа содержит `detail` равный `Invalid WireGuard config`

### Requirement: Неподдерживаемые протоколы отклоняются

Система SHALL отклонять сырой ввод, который не соответствует поддерживаемому протоколу или форме WireGuard config.

#### Scenario: Отклонение неподдерживаемого протокола

- **WHEN** клиент отправляет неподдерживаемый сырой ввод в `/api/v1/convert`
- **THEN** статус ответа равен 400, а тело ответа содержит `detail` равный `Unsupported protocol`

### Requirement: Output rendering поддерживает YAML и JSON

Система SHALL рендерить Clash-compatible YAML-текст при `out_type` равном `yaml` и JSON-текст при `out_type` равном `json`.

#### Scenario: Рендеринг YAML-вывода

- **WHEN** клиент отправляет валидный сырой ввод с `out_type` равным `yaml`
- **THEN** статус ответа равен 200, а поле `result` содержит YAML-текст, готовый для вставки как Clash-нода

#### Scenario: Рендеринг JSON-вывода

- **WHEN** клиент отправляет валидный сырой ввод с `out_type` равным `json`
- **THEN** статус ответа равен 200, а поле `result` содержит JSON-текст, готовый для копирования и вставки

#### Scenario: Отклонение невалидного типа выхода

- **WHEN** клиент отправляет валидный сырой ввод с неподдерживаемым `out_type`
- **THEN** статус ответа равен 400, а тело ответа содержит `detail` равный `Invalid output type`

### Requirement: Health endpoint сообщает статус сервиса

Система SHALL предоставлять `GET /api/v1/health`, возвращающий HTTP 200 с `{"status": "ok"}`.

#### Scenario: Health check успешен

- **WHEN** клиент запрашивает `/api/v1/health`
- **THEN** статус ответа равен 200, а тело ответа равно `{"status": "ok"}`
