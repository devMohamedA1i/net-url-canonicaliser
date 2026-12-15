import json

from net_url_canonicaliser import canonicalise, equivalent, remove_dot_segments
from net_url_canonicaliser.cli import main


def test_dot_segments_and_ports():
    assert remove_dot_segments("/a/b/../c/./d") == "/a/c/d"
    assert canonicalise("HTTP://Example.COM:80/a/../b") == "http://example.com/b"


def test_tracking_and_sorting():
    url = "https://EXAMPLE.com:443/path?utm_source=x&b=2&a=1#frag"
    assert canonicalise(url) == "https://example.com/path?a=1&b=2"
    assert canonicalise(url, strip_tracking=False, drop_fragment=False).endswith("#frag")
    assert equivalent("https://example.com/?b=2&a=1", "https://EXAMPLE.com:443/?a=1&b=2")


def test_percent_normalisation():
    assert canonicalise("https://example.com/%7euser/%2f") == "https://example.com/~user/%2F"


def test_cli(capsys):
    assert main(["https://Example.com:443/?utm_source=x&b=2&a=1", "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == ["https://example.com/?a=1&b=2"]
