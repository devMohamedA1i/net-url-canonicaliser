# net-url-canonicaliser

RFC-3986 URL normalizer with dot-segment removal, percent-encoding normalization, default-port elision, query sorting, and tracking-parameter stripping. A Python package for networking, protocols, proxies, and parsers that runs locally, with a test suite designed to pass completely offline.

## Problem

The same resource appears under dozens of URL spellings, breaking caches and dedupe. Canonicalisation collapses them to one deterministic form.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Canonicalise a URL:

```bash
net-url-canonicaliser "HTTPS://Example.COM:443/a/../b?utm_source=x&b=2&a=1#top"
```

3. Keep the fragment when needed:

```bash
net-url-canonicaliser "https://example.com/p#section" --keep-fragment --json
```

## Architecture

Scheme/host lowercased, default ports dropped, percent-encoded unreserved characters decoded (others uppercased), dot segments resolved per RFC 3986, query pairs sorted after tracking params (`utm_*`, `fbclid`, `gclid`, …) are stripped.

## Usage

```python
from net_url_canonicaliser import canonicalise

print(canonicalise("HTTP://Example.COM:80/a/../b"))
```

CLI flags: positional `urls` (or stdin lines), `--keep-fragment`, `--keep-tracking`, `--no-sort`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
