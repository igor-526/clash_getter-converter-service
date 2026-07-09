import pytest

from core.exceptions import ClientError
from core.services.parsers import (
    detect_protocol,
    parse_hysteria2,
    parse_node,
    parse_vless,
    parse_wireguard,
)


def test_parse_vless_from_documented_example(vless_raw: str) -> None:
    node = parse_vless(vless_raw)

    assert node.protocol == "vless"
    assert node.name == "Staging (VLESS)"
    assert node.server == "mistral-edge-482.test"
    assert node.port == 443
    assert node.uuid == "9c1d7e30-4f2a-48ab-9f16-3b6e58d4a2c9"
    assert node.network == "tcp"
    assert node.flow == "xtls-rprx-vision"
    assert node.tls is True
    assert node.servername == "assets-lumen-917.test"
    assert node.reality_public_key == "Qx7mN9rV2sP4tY8uA6wB1cD3eF5gH7jK9lM0nP2qR4s"
    assert node.reality_short_id == "a7f3c91d8b024e6a"
    assert node.client_fingerprint == "chrome"


def test_parse_hysteria2_from_documented_example(hysteria2_raw: str) -> None:
    node = parse_hysteria2(hysteria2_raw)

    assert node.protocol == "hysteria2"
    assert node.name == "Staging (HYST)"
    assert node.server == "orion-hysteria-736.test"
    assert node.port == 443
    assert node.password == "t9xq4m7v2n6p1r8s"
    assert node.sni == "orion-hysteria-736.test"
    assert node.alpn == ["h3"]
    assert node.obfs == "salamander"
    assert node.obfs_password == "z4b7k2q9v5c1m8na"
    assert node.skip_cert_verify is False
    assert node.client_fingerprint == "chrome"


def test_parse_wireguard_from_documented_example(wireguard_raw: str) -> None:
    node = parse_wireguard(wireguard_raw, name="🇫🇮 Helsinki (WG)")

    assert node.protocol == "wireguard"
    assert node.name == "🇫🇮 Helsinki (WG)"
    assert node.server == "198.51.100.74"
    assert node.port == 51873
    assert node.ip == "10.89.47.12"
    assert node.ipv6 == "fd86:1a2b:3c4d::12"
    assert node.private_key == "k9Jd4mQ2sV7xN0pL6rT8yA3bC5eF1hG4iK6mN8qP0s="
    assert node.public_key == "p3Lw8nR5vK1sQ9xD4zF6gH2jM7cB0tY8uA5eC1rN6k="
    assert node.pre_shared_key == "r8Tq2vM5nB7xC1zL4pH9sW3dF6gJ0kA2yE5uI7oP9m="
    assert node.reserved == [0, 0, 0]
    assert node.mtu == 1280
    assert node.udp is True


@pytest.mark.parametrize(
    ("raw_fixture", "expected_protocol"),
    [
        ("vless_raw", "vless"),
        ("hysteria2_raw", "hysteria2"),
        ("wireguard_raw", "wireguard"),
    ],
)
def test_detect_protocol_for_supported_inputs(
    request: pytest.FixtureRequest,
    raw_fixture: str,
    expected_protocol: str,
) -> None:
    assert detect_protocol(request.getfixturevalue(raw_fixture)) == expected_protocol


def test_parse_node_uses_explicit_name(vless_raw: str) -> None:
    node = parse_node(vless_raw, name="custom node")

    assert node.protocol == "vless"
    assert node.name == "custom node"


@pytest.mark.parametrize(
    ("raw", "expected_message"),
    [
        ("ftp://unused-source-671.test/node", "Unsupported protocol"),
        ("vless://missing-host", "Invalid VLESS link"),
        ("hysteria2://missing-host", "Invalid Hysteria2 link"),
        (
            "[Interface]\nPrivateKey = r4v8m2q6\n[Peer]\nPublicKey = p9n3x7c1",
            "Invalid WireGuard config",
        ),
    ],
)
def test_parser_client_errors(raw: str, expected_message: str) -> None:
    with pytest.raises(ClientError, match=expected_message):
        parse_node(raw)
