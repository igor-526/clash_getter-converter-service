import json

import pytest
import yaml

from core.exceptions import ClientError
from core.schemas.convert import ConvertInDto
from core.services.conversion import ConvertService


def test_convert_service_returns_yaml_by_default(vless_raw: str) -> None:
    service = ConvertService()

    result = service.convert(convert_data=ConvertInDto(raw=vless_raw))

    assert result.protocol == "vless"
    rendered = yaml.safe_load(result.result)
    assert rendered[0]["name"] == "Staging (VLESS)"
    assert rendered[0]["type"] == "vless"


def test_convert_service_treats_null_out_type_as_yaml(hysteria2_raw: str) -> None:
    service = ConvertService()

    result = service.convert(
        convert_data=ConvertInDto(raw=hysteria2_raw, out_type=None)
    )

    assert result.protocol == "hysteria2"
    rendered = yaml.safe_load(result.result)
    assert rendered[0]["type"] == "hysteria2"
    assert rendered[0]["password"] == "t9xq4m7v2n6p1r8s"


def test_convert_service_returns_json_text(wireguard_raw: str) -> None:
    service = ConvertService()

    result = service.convert(
        convert_data=ConvertInDto(
            raw=wireguard_raw,
            name="🇫🇮 Helsinki (WG)",
            out_type="json",
        )
    )

    assert result.protocol == "wireguard"
    rendered = json.loads(result.result)
    assert rendered["protocol"] == "wireguard"
    assert rendered["name"] == "🇫🇮 Helsinki (WG)"
    assert rendered["server"] == "198.51.100.74"


def test_convert_service_uses_deterministic_name_fallback() -> None:
    service = ConvertService()
    raw = (
        "hysteria2://t7p4s9k2m5n8q1v6@fallback-hysteria-204.test:443?alpn=h3"
        "&obfs=salamander&obfs-password=n6q2v8b4m1x7r9c5"
    )

    result = service.convert(convert_data=ConvertInDto(raw=raw, out_type="json"))

    rendered = json.loads(result.result)
    assert rendered["name"] == "hysteria2 node"


@pytest.mark.parametrize(
    ("convert_data", "expected_message"),
    [
        (ConvertInDto(raw="ssh://unused-relay-315.test:22"), "Unsupported protocol"),
        (ConvertInDto(raw="vless://missing-host"), "Invalid VLESS link"),
        (ConvertInDto(raw="hysteria2://missing-host"), "Invalid Hysteria2 link"),
        (
            ConvertInDto(
                raw="[Interface]\nPrivateKey = r4v8m2q6\n[Peer]\nPublicKey = p9n3x7c1",
            ),
            "Invalid WireGuard config",
        ),
        (
            ConvertInDto(
                raw="vless://draft-user@unused-vless-509.test:443", out_type="toml"
            ),
            "Invalid output type",
        ),
    ],
)
def test_convert_service_maps_client_errors(
    convert_data: ConvertInDto,
    expected_message: str,
) -> None:
    service = ConvertService()

    with pytest.raises(ClientError, match=expected_message):
        service.convert(convert_data=convert_data)
