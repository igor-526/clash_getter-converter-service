from typing import Literal

from pydantic import BaseModel


class BaseNodeDto(BaseModel):
    protocol: str
    name: str
    server: str
    port: int
    udp: bool = True


class VlessNodeDto(BaseNodeDto):
    protocol: Literal["vless"] = "vless"
    uuid: str
    network: str
    flow: str | None = None
    tls: bool
    servername: str | None = None
    reality_public_key: str | None = None
    reality_short_id: str | None = None
    client_fingerprint: str | None = None


class Hysteria2NodeDto(BaseNodeDto):
    protocol: Literal["hysteria2"] = "hysteria2"
    password: str
    sni: str | None = None
    alpn: list[str] = []
    obfs: str | None = None
    obfs_password: str | None = None
    skip_cert_verify: bool = False
    client_fingerprint: str | None = None


class WireGuardNodeDto(BaseNodeDto):
    protocol: Literal["wireguard"] = "wireguard"
    ip: str
    ipv6: str | None = None
    private_key: str
    public_key: str
    pre_shared_key: str | None = None
    reserved: list[int] = [0, 0, 0]
    mtu: int = 1280


NodeDto = VlessNodeDto | Hysteria2NodeDto | WireGuardNodeDto
