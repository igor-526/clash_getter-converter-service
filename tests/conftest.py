import sys
from pathlib import Path

import pytest

SRC_ROOT = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_ROOT))


@pytest.fixture
def vless_raw() -> str:
    return (
        "vless://9c1d7e30-4f2a-48ab-9f16-3b6e58d4a2c9@"
        "mistral-edge-482.test:443?encryption=none&flow=xtls-rprx-vision"
        "&fp=chrome&pbk=Qx7mN9rV2sP4tY8uA6wB1cD3eF5gH7jK9lM0nP2qR4s"
        "&security=reality&sid=a7f3c91d8b024e6a&sni=assets-lumen-917.test"
        "&spx=%2Fz8kP4vTn2bQ7&type=tcp#QA%20-%20Staging%20-%20VLESS-alpha"
    )


@pytest.fixture
def hysteria2_raw() -> str:
    return (
        "hysteria2://t9xq4m7v2n6p1r8s@orion-hysteria-736.test:443"
        "?alpn=h3&fm=%7B%22udp%22%3A%5B%7B%22settings%22%3A%7B"
        "%22password%22%3A%22z4b7k2q9v5c1m8na%22%7D%2C%22type%22"
        "%3A%22salamander%22%7D%5D%7D&fp=chrome&obfs=salamander"
        "&obfs-password=z4b7k2q9v5c1m8na&security=tls"
        "&sni=orion-hysteria-736.test#QA%20-%20Staging%20-%20HYSTERIA-alpha"
    )


@pytest.fixture
def wireguard_raw() -> str:
    return """
[Interface]
PrivateKey = k9Jd4mQ2sV7xN0pL6rT8yA3bC5eF1hG4iK6mN8qP0s=
Address = 10.89.47.12/32,fd86:1a2b:3c4d::12/128
DNS = 1.1.1.1,8.8.8.8

[Peer]
PublicKey = p3Lw8nR5vK1sQ9xD4zF6gH2jM7cB0tY8uA5eC1rN6k=
PresharedKey = r8Tq2vM5nB7xC1zL4pH9sW3dF6gJ0kA2yE5uI7oP9m=
Endpoint = 198.51.100.74:51873
AllowedIPs = 0.0.0.0/0,::/0
"""
