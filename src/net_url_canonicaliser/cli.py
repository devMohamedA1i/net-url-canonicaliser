"""CLI for net-url-canonicaliser."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import canonicalise


def build_parser():
    p = argparse.ArgumentParser(
        prog="net-url-canonicaliser", description="Canonicalise URLs (RFC 3986)."
    )
    p.add_argument("urls", nargs="*", help="URLs (default: read stdin lines)")
    p.add_argument("--keep-fragment", action="store_true")
    p.add_argument("--keep-tracking", action="store_true")
    p.add_argument("--no-sort", action="store_true")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    urls = args.urls or [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
    results = [
        canonicalise(
            u,
            strip_tracking=not args.keep_tracking,
            sort_query=not args.no_sort,
            drop_fragment=not args.keep_fragment,
        )
        for u in urls
    ]
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print("\n".join(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
