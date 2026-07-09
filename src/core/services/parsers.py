from configparser import ConfigParser
from io import StringIO
from urllib.parse import parse_qs, unquote, urlparse

from pydantic import ValidationError

from core.exceptions import ClientError
from core.schemas.nodes import (
    Hysteria2NodeDto,
    NodeDto,
    VlessNodeDto,
    WireGuardNodeDto,
)

FALLBACK_NAMES = {
    "vless": "vless node",
    "hysteria2": "hysteria2 node",
    "wireguard": "wireguard node",
}

COUNTRY_FLAGS = {
    "NL": "🇳🇱",
    "HK": "🇭🇰",
    "FI": "🇫🇮",
}


class WireGuardConfigParser(ConfigParser):
    def optionxform(self, optionstr: str) -> str:
        return optionstr


def detect_protocol(raw: str) -> str:
    stripped = raw.strip()
    lowered = stripped.lower()
    if lowered.startswith("vless://"):
        return "vless"
    if lowered.startswith("hysteria2://"):
        return "hysteria2"
    if _looks_like_wireguard(stripped):
        return "wireguard"
    raise ClientError("Unsupported protocol")


def parse_node(raw: str, *, name: str | None = None) -> NodeDto:
    protocol = detect_protocol(raw)
    if protocol == "vless":
        return parse_vless(raw, name=name)
    if protocol == "hysteria2":
        return parse_hysteria2(raw, name=name)
    return parse_wireguard(raw, name=name)


def parse_vless(raw: str, *, name: str | None = None) -> VlessNodeDto:
    try:
        parsed = urlparse(raw.strip())
        query = parse_qs(parsed.query)
        security = _first(query, "security")
        node = VlessNodeDto(
            name=_resolve_name(
                requested_name=name,
                fragment=parsed.fragment,
                protocol="vless",
            ),
            server=_require(parsed.hostname),
            port=_require_port(parsed.port),
            uuid=_require(parsed.username),
            network=_require(_first(query, "type")),
            flow=_first(query, "flow"),
            tls=security in {"tls", "reality"},
            servername=_first(query, "sni"),
            reality_public_key=_first(query, "pbk"),
            reality_short_id=_first(query, "sid"),
            client_fingerprint=_first(query, "fp"),
        )
    except TypeError, ValueError, ValidationError:
        raise ClientError("Invalid VLESS link") from None

    if security == "reality" and not node.reality_public_key:
        raise ClientError("Invalid VLESS link")
    return node


def parse_hysteria2(raw: str, *, name: str | None = None) -> Hysteria2NodeDto:
    try:
        parsed = urlparse(raw.strip())
        query = parse_qs(parsed.query)
        node = Hysteria2NodeDto(
            name=_resolve_name(
                requested_name=name,
                fragment=parsed.fragment,
                protocol="hysteria2",
            ),
            server=_require(parsed.hostname),
            port=_require_port(parsed.port),
            password=_require(parsed.username),
            sni=_first(query, "sni"),
            alpn=_split_csv(_first(query, "alpn")),
            obfs=_first(query, "obfs"),
            obfs_password=_first(query, "obfs-password"),
            client_fingerprint=_first(query, "fp"),
        )
    except TypeError, ValueError, ValidationError:
        raise ClientError("Invalid Hysteria2 link") from None
    return node


def parse_wireguard(raw: str, *, name: str | None = None) -> WireGuardNodeDto:
    parser = WireGuardConfigParser()
    try:
        parser.read_file(StringIO(raw.strip()))
        interface = parser["Interface"]
        peer = parser["Peer"]
        endpoint_host, endpoint_port = _parse_endpoint(_require(peer.get("Endpoint")))
        ipv4, ipv6 = _parse_addresses(_require(interface.get("Address")))
        return WireGuardNodeDto(
            name=name or FALLBACK_NAMES["wireguard"],
            server=endpoint_host,
            port=endpoint_port,
            ip=ipv4,
            ipv6=ipv6,
            private_key=_require(interface.get("PrivateKey")),
            public_key=_require(peer.get("PublicKey")),
            pre_shared_key=peer.get("PresharedKey"),
        )
    except KeyError, TypeError, ValueError, ValidationError:
        raise ClientError("Invalid WireGuard config") from None


def _looks_like_wireguard(raw: str) -> bool:
    markers = ("[Interface]", "[Peer]", "PrivateKey", "PublicKey", "Endpoint")
    return any(marker in raw for marker in markers)


def _first(query: dict[str, list[str]], key: str) -> str | None:
    values = query.get(key)
    if not values:
        return None
    return values[0]


def _require(value: str | None) -> str:
    if value is None or value == "":
        raise ValueError
    return value


def _require_port(value: int | None) -> int:
    if value is None:
        raise ValueError
    return value


def _split_csv(value: str | None) -> list[str]:
    if not value:
        return []
    return [part for part in value.split(",") if part]


def _resolve_name(*, requested_name: str | None, fragment: str, protocol: str) -> str:
    if requested_name:
        return requested_name

    fragment_name = _name_from_fragment(fragment=fragment, protocol=protocol)
    if fragment_name:
        return fragment_name
    return FALLBACK_NAMES[protocol]


def _name_from_fragment(*, fragment: str, protocol: str) -> str | None:
    if not fragment:
        return None

    parts = [part.strip() for part in unquote(fragment).split(" - ") if part.strip()]
    if not parts:
        return None

    location = parts[1] if len(parts) >= 2 else parts[0]
    country = location if location == "HK" else parts[0]
    label = "HYST" if protocol == "hysteria2" else protocol.upper()
    flag = COUNTRY_FLAGS.get(country)
    if flag:
        return f"{flag} {location} ({label})"
    return f"{location} ({label})"


def _parse_addresses(addresses: str) -> tuple[str, str | None]:
    ipv4 = None
    ipv6 = None
    for address in [item.strip().split("/", 1)[0] for item in addresses.split(",")]:
        if ":" in address:
            ipv6 = ipv6 or address
        elif address:
            ipv4 = ipv4 or address
    if ipv4 is None:
        raise ValueError
    return ipv4, ipv6


def _parse_endpoint(endpoint: str) -> tuple[str, int]:
    if endpoint.startswith("["):
        host, _, port = endpoint[1:].partition("]:")
    else:
        host, _, port = endpoint.rpartition(":")
    if not host or not port:
        raise ValueError
    return host, int(port)
