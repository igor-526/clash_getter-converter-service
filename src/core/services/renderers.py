import json
from typing import Any

import yaml

from core.schemas.nodes import (
    Hysteria2NodeDto,
    NodeDto,
    VlessNodeDto,
    WireGuardNodeDto,
)


def render_yaml(node: NodeDto) -> str:
    return yaml.safe_dump(
        [_to_clash_mapping(node)],
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
    )


def render_json(node: NodeDto) -> str:
    return json.dumps(node.model_dump(), ensure_ascii=False)


def _to_clash_mapping(node: NodeDto) -> dict[str, Any]:
    if isinstance(node, VlessNodeDto):
        result: dict[str, Any] = {
            "name": node.name,
            "type": "vless",
            "server": node.server,
            "port": node.port,
        }
        _set_optional(result, "flow", node.flow)
        result.update(
            {
                "uuid": node.uuid,
                "network": node.network,
                "udp": node.udp,
                "tls": node.tls,
            }
        )
        _set_optional(result, "servername", node.servername)
        if node.reality_public_key:
            result["reality-opts"] = {"public-key": node.reality_public_key}
            _set_optional(
                result["reality-opts"],
                "short-id",
                node.reality_short_id,
            )
        _set_optional(result, "client-fingerprint", node.client_fingerprint)
        return result

    if isinstance(node, Hysteria2NodeDto):
        result = {
            "name": node.name,
            "type": "hysteria2",
            "server": node.server,
            "port": node.port,
            "password": node.password,
        }
        _set_optional(result, "sni", node.sni)
        if node.alpn:
            result["alpn"] = node.alpn
        _set_optional(result, "obfs", node.obfs)
        _set_optional(result, "obfs-password", node.obfs_password)
        result.update(
            {
                "skip-cert-verify": node.skip_cert_verify,
                "client-fingerprint": node.client_fingerprint,
                "udp": node.udp,
            }
        )
        return result

    if isinstance(node, WireGuardNodeDto):
        result = {
            "name": node.name,
            "type": "wireguard",
            "server": node.server,
            "port": node.port,
            "ip": node.ip,
        }
        _set_optional(result, "ipv6", node.ipv6)
        result.update(
            {
                "private-key": node.private_key,
                "public-key": node.public_key,
                "reserved": node.reserved,
                "mtu": node.mtu,
                "udp": node.udp,
            }
        )
        _set_optional(result, "pre-shared-key", node.pre_shared_key)
        return result


def _set_optional(data: dict[str, Any], key: str, value: Any) -> None:
    if value is not None:
        data[key] = value
