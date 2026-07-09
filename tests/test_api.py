import json

import httpx
import pytest
import yaml

from core.settings import Settings, settings
from main import create_app


@pytest.mark.asyncio
async def test_health_endpoint() -> None:
    async with _client() as client:
        response = await client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_cors_allows_configured_frontend_origin(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(settings, "cors_allowed_origins_raw", "http://panel-824.test")

    async with _client() as client:
        response = await client.options(
            "/api/v1/convert",
            headers={
                "Origin": "http://panel-824.test",
                "Access-Control-Request-Method": "POST",
            },
        )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://panel-824.test"


def test_settings_read_values_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DEBUG", "true")
    monkeypatch.setenv("SWAGGER_TITLE", "Custom API")
    monkeypatch.setenv("WORKERS", "3")
    monkeypatch.setenv(
        "CORS_ALLOWED_ORIGINS",
        "http://panel-824.test, https://console-391.test",
    )

    settings = Settings()

    assert settings.debug is True
    assert settings.swagger_title == "Custom API"
    assert settings.workers == 3
    assert settings.cors_allowed_origins == [
        "http://panel-824.test",
        "https://console-391.test",
    ]


@pytest.mark.asyncio
async def test_convert_vless_success(vless_raw: str) -> None:
    async with _client() as client:
        response = await client.post(
            "/api/v1/convert",
            json={"raw": vless_raw, "name": "custom vless", "out_type": "yaml"},
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["protocol"] == "vless"
    rendered = yaml.safe_load(payload["result"])
    assert rendered[0]["name"] == "custom vless"
    assert rendered[0]["type"] == "vless"


@pytest.mark.asyncio
async def test_convert_hysteria2_success(hysteria2_raw: str) -> None:
    async with _client() as client:
        response = await client.post("/api/v1/convert", json={"raw": hysteria2_raw})

    assert response.status_code == 200
    payload = response.json()
    assert payload["protocol"] == "hysteria2"
    assert isinstance(payload["result"], str)
    rendered = yaml.safe_load(payload["result"])
    assert rendered[0]["name"] == "Staging (HYST)"
    assert rendered[0]["type"] == "hysteria2"


@pytest.mark.asyncio
async def test_convert_wireguard_success(wireguard_raw: str) -> None:
    async with _client() as client:
        response = await client.post(
            "/api/v1/convert",
            json={
                "raw": wireguard_raw,
                "name": "🇫🇮 Helsinki (WG)",
                "out_type": "json",
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["protocol"] == "wireguard"
    assert isinstance(payload["result"], str)
    rendered = json.loads(payload["result"])
    assert rendered["name"] == "🇫🇮 Helsinki (WG)"
    assert rendered["protocol"] == "wireguard"


@pytest.mark.asyncio
async def test_convert_rejects_unsupported_protocol() -> None:
    async with _client() as client:
        response = await client.post(
            "/api/v1/convert",
            json={"raw": "ssh://unused-relay-315.test:22"},
        )

    assert response.status_code == 400
    assert response.json() == {"detail": "Unsupported protocol"}


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("raw", "expected_detail"),
    [
        ("vless://missing-host", "Invalid VLESS link"),
        ("hysteria2://missing-host", "Invalid Hysteria2 link"),
        (
            "[Interface]\nPrivateKey = r4v8m2q6\n[Peer]\nPublicKey = p9n3x7c1",
            "Invalid WireGuard config",
        ),
    ],
)
async def test_convert_rejects_invalid_supported_input(
    raw: str,
    expected_detail: str,
) -> None:
    async with _client() as client:
        response = await client.post("/api/v1/convert", json={"raw": raw})

    assert response.status_code == 400
    assert response.json() == {"detail": expected_detail}


@pytest.mark.asyncio
async def test_convert_rejects_invalid_output_type(vless_raw: str) -> None:
    async with _client() as client:
        response = await client.post(
            "/api/v1/convert",
            json={"raw": vless_raw, "out_type": "toml"},
        )

    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid output type"}


@pytest.mark.asyncio
async def test_convert_rejects_invalid_request_body() -> None:
    async with _client() as client:
        response = await client.post("/api/v1/convert", json={"out_type": "yaml"})

    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid request body"}


def _client() -> httpx.AsyncClient:
    return httpx.AsyncClient(
        transport=httpx.ASGITransport(app=create_app()),
        base_url="http://testserver",
    )
