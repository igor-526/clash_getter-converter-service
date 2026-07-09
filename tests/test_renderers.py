import json

import yaml

from core.services.parsers import parse_hysteria2, parse_vless, parse_wireguard
from core.services.renderers import render_json, render_yaml


def test_render_yaml_vless_clash_node(vless_raw: str) -> None:
    node = parse_vless(vless_raw)

    rendered = yaml.safe_load(render_yaml(node))

    assert rendered == [
        {
            "name": "Staging (VLESS)",
            "type": "vless",
            "server": "mistral-edge-482.test",
            "port": 443,
            "flow": "xtls-rprx-vision",
            "uuid": "9c1d7e30-4f2a-48ab-9f16-3b6e58d4a2c9",
            "network": "tcp",
            "udp": True,
            "tls": True,
            "servername": "assets-lumen-917.test",
            "reality-opts": {
                "public-key": "Qx7mN9rV2sP4tY8uA6wB1cD3eF5gH7jK9lM0nP2qR4s",
                "short-id": "a7f3c91d8b024e6a",
            },
            "client-fingerprint": "chrome",
        }
    ]


def test_render_yaml_hysteria2_clash_node(hysteria2_raw: str) -> None:
    node = parse_hysteria2(hysteria2_raw)

    rendered = yaml.safe_load(render_yaml(node))

    assert rendered == [
        {
            "name": "Staging (HYST)",
            "type": "hysteria2",
            "server": "orion-hysteria-736.test",
            "port": 443,
            "password": "t9xq4m7v2n6p1r8s",
            "sni": "orion-hysteria-736.test",
            "alpn": ["h3"],
            "obfs": "salamander",
            "obfs-password": "z4b7k2q9v5c1m8na",
            "skip-cert-verify": False,
            "client-fingerprint": "chrome",
            "udp": True,
        }
    ]


def test_render_yaml_wireguard_clash_node(wireguard_raw: str) -> None:
    node = parse_wireguard(wireguard_raw, name="🇫🇮 Helsinki (WG)")

    rendered = yaml.safe_load(render_yaml(node))

    assert rendered == [
        {
            "name": "🇫🇮 Helsinki (WG)",
            "type": "wireguard",
            "server": "198.51.100.74",
            "port": 51873,
            "ip": "10.89.47.12",
            "ipv6": "fd86:1a2b:3c4d::12",
            "private-key": "k9Jd4mQ2sV7xN0pL6rT8yA3bC5eF1hG4iK6mN8qP0s=",
            "public-key": "p3Lw8nR5vK1sQ9xD4zF6gH2jM7cB0tY8uA5eC1rN6k=",
            "reserved": [0, 0, 0],
            "mtu": 1280,
            "udp": True,
            "pre-shared-key": "r8Tq2vM5nB7xC1zL4pH9sW3dF6gJ0kA2yE5uI7oP9m=",
        }
    ]


def test_render_json_returns_normalized_node_text(vless_raw: str) -> None:
    node = parse_vless(vless_raw)

    rendered = json.loads(render_json(node))

    assert rendered["protocol"] == "vless"
    assert rendered["name"] == "Staging (VLESS)"
    assert rendered["server"] == "mistral-edge-482.test"
    assert (
        rendered["reality_public_key"] == "Qx7mN9rV2sP4tY8uA6wB1cD3eF5gH7jK9lM0nP2qR4s"
    )
