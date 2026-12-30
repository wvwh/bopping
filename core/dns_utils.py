"""
BOPPING — DNS utilities (key-free)

Resolves DNS records WITHOUT any API key by using public DNS-over-HTTPS
(DoH) resolvers. Falls back to the local system resolver for A records.

No account, token, or paid provider is required: DoH is a free, open
standard served by Cloudflare and Google.
"""

import socket
from core import http_client

# Public DoH resolvers (JSON API, no key required).
_DOH_ENDPOINTS = [
    "https://cloudflare-dns.com/dns-query?name={name}&type={rtype}",
    "https://dns.google/resolve?name={name}&type={rtype}",
]

# Numeric DNS record types → human labels for the JSON DoH answer.
_TYPE_NAMES = {
    1: "A", 2: "NS", 5: "CNAME", 6: "SOA", 15: "MX",
    16: "TXT", 28: "AAAA", 33: "SRV", 257: "CAA",
}


def resolve(name: str, rtype: str = "A") -> list[str]:
    """
    Return a list of record values for ``name`` of type ``rtype``.

    Tries each DoH resolver in turn. Returns an empty list on failure.
    """
    name = name.strip().rstrip(".")
    for tpl in _DOH_ENDPOINTS:
        url = tpl.format(name=name, rtype=rtype)
        r = http_client.get(url, headers={"accept": "application/dns-json"})
        if not r or r.status_code != 200:
            continue
        try:
            payload = r.json()
        except ValueError:
            continue

        answers = payload.get("Answer") or []
        values: list[str] = []
        for ans in answers:
            data = str(ans.get("data", "")).strip()
            if not data:
                continue
            # MX records look like "10 mail.example.com." → keep as-is but tidy.
            values.append(data.rstrip("."))
        if values:
            return values
    return []


def resolve_all(name: str, rtypes: tuple[str, ...] = ("A", "AAAA", "MX", "NS", "TXT", "CNAME")) -> dict:
    """Resolve several record types at once, keyed by type."""
    out: dict[str, list[str]] = {}
    for rtype in rtypes:
        vals = resolve(name, rtype)
        if vals:
            out[rtype] = vals
    return out


def mx_hosts(domain: str) -> list[str]:
    """
    Return mail-exchange hostnames for ``domain``, sorted by priority.

    Each MX answer is ``"<priority> <host>"``; we sort by priority and strip
    it, returning just the mail server hostnames.
    """
    records = resolve(domain, "MX")
    parsed: list[tuple[int, str]] = []
    for rec in records:
        parts = rec.split()
        if len(parts) == 2 and parts[0].isdigit():
            parsed.append((int(parts[0]), parts[1].rstrip(".")))
        else:
            parsed.append((50, rec.rstrip(".")))
    parsed.sort(key=lambda x: x[0])
    return [host for _, host in parsed]


def a_record(domain: str) -> str | None:
    """Resolve a single A record, DoH first, local resolver as fallback."""
    vals = resolve(domain, "A")
    if vals:
        return vals[0]
    try:
        return socket.gethostbyname(domain)
    except Exception:
        return None
