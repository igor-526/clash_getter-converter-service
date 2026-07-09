# Vless
## Exmaple 1.
**RAW:**
```plaintext
vless://61...d1e9@nl.xxx.ru:443?encryption=none&flow=xtls-rprx-vision&fp=chrome&pbk=YYR-uWiju4...fSLRGs&security=reality&sid=2cdc76710e07dc64&sni=www.cloudflare.com&spx=%...y3V&type=tcp#NL%20-%20Dronten%20-%20VLESS-igor
```
**OUTPUT:**
```plaintext
  - name: "🇳🇱 Dronten (VLESS)"
    type: vless
    server: nl.xxx.ru
    port: 443
    flow: xtls-rprx-vision
    uuid: 61f...e9
    network: tcp
    udp: true
    tls: true
    servername: www.cloudflare.com
    reality-opts:
      public-key: Y...WfSLRGs
      short-id: 2c...c64
    client-fingerprint: chrome
```

# Hysteria2
## Exmaple 1.
**RAW:**
```plaintext
hysteria2://lj...219@nl.xxx.ru:443?alpn=h3&fm=%7B%22udp%22%3A%5B%7B%22settings%22%3A%7B%22password%22%3A%22vwl...xmo%22%7D%2C%22type%22%3A%22salamander%22%7D%5D%7D&fp=chrome&obfs=salamander&obfs-password=vwlg8...mo&security=tls&sni=nl.xxx.ru#NL%20-%20Dronten%20-%20HYSTERIA-igor
```
**OUTPUT:**
```yaml
  - name: "🇳🇱 Dronten (HYST)"
    type: hysteria2
    server: nl.xxx.ru
    port: 443
    password: lj9v...r219
    sni: nl.xxx.ru
    alpn:
      - h3
    obfs: salamander
    obfs-password: vwl...2xmo
    skip-cert-verify: false
    client-fingerprint: chrome
    udp: true
```

# WireGuard
## Exmaple 1.
**RAW:**
```plaintext
[Interface]
PrivateKey = 2H...FvWe3U=
Address = 1...26/32,fd...::26/128
DNS = 1.1.1.1,8.8.8.8

[Peer]
PublicKey = 4C6/CR140...FU=
PresharedKey = Q4u...er1M=
Endpoint = 1...8:6...0
AllowedIPs = 0.0.0.0/0,::/0

```
**OUTPUT:**
```plaintext
  - name: "🇫🇮 Helsinki (WG)"
    type: wireguard
    server: 1...8
    port: 61260
    ip: 1...6
    ipv6: f...6
    private-key: 2...We3U=
    public-key: 4C...FU=
    pre-shared-key: Q4ur...r1M=
    reserved: [0, 0, 0]
    mtu: 1280
    udp: true
```