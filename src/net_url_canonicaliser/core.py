"""RFC 3986 URL canonicalisation and tracking-parameter stripping."""

from __future__ import annotations

import re
from urllib.parse import parse_qsl, quote, urlencode, urlparse, urlunparse

TRACKING_PARAMS = {
    "utm_source",
    "utm_medium",
    "utm_campaign",
    "utm_term",
    "utm_content",
    "fbclid",
    "gclid",
    "msclkid",
    "mc_cid",
    "mc_eid",
    "igshid",
    "ref",
}
UNRESERVED = re.compile(r"%([0-9A-Fa-f]{2})")
DEFAULT_PORTS = {"http": 80, "https": 443, "ftp": 21, "ws": 80, "wss": 443}


def _normalize_percent(text):
    def repl(match):
        char = chr(int(match.group(1), 16))
        if char.isascii() and (char.isalnum() or char in "-._~"):
            return char
        return "%" + match.group(1).upper()

    return UNRESERVED.sub(repl, text)


def remove_dot_segments(path):
    output = []
    for segment in str(path).split("/"):
        if segment == ".":
            continue
        if segment == "..":
            if output and output[-1] != "":
                output.pop()
            continue
        output.append(segment)
    result = "/".join(output)
    if path.startswith("/") and not result.startswith("/"):
        result = "/" + result
    if path.endswith(("/.", "/..")) and not result.endswith("/"):
        result += "/"
    return result or ("/" if path.startswith("/") else "")


def canonicalise(url, strip_tracking=True, sort_query=True, drop_fragment=True):
    parsed = urlparse(str(url).strip())
    scheme = parsed.scheme.lower()
    host = (parsed.hostname or "").lower()
    if ":" in host and not host.startswith("["):
        host = f"[{host}]"
    port = parsed.port
    netloc = host
    if parsed.username:
        auth = parsed.username
        if parsed.password:
            auth += ":" + parsed.password
        netloc = f"{auth}@{netloc}"
    if port and DEFAULT_PORTS.get(scheme) != port:
        netloc += f":{port}"
    elif port and DEFAULT_PORTS.get(scheme) == port:
        pass
    path = remove_dot_segments(_normalize_percent(parsed.path or ""))
    params = parse_qsl(parsed.query, keep_blank_values=True)
    if strip_tracking:
        params = [(k, v) for k, v in params if k.lower() not in TRACKING_PARAMS]
    if sort_query:
        params = sorted(params)
    query = urlencode(params, doseq=True, quote_via=quote)
    fragment = "" if drop_fragment else parsed.fragment
    return urlunparse((scheme, netloc, path, parsed.params, query, fragment))


def canonical_key(url):
    return canonicalise(url)


def equivalent(a, b, **kwargs):
    return canonicalise(a, **kwargs) == canonicalise(b, **kwargs)
