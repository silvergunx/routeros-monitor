import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
from caddyhosts import hosts_from

cfg = {"srv0": {"listen": [":443"], "routes": [
    {"match": [{"host": ["panel.example.org"]}], "handle": [{"handler": "subroute", "routes": [
        {"match": [{"host": ["Inner.Example.org"]}], "handle": []}]}]},
    {"match": [{"host": ["example.com", "www.example.com"]}], "handle": []},
    {"handle": [{"handler": "reverse_proxy"}]}]}}
assert hosts_from(cfg) == {"panel.example.org", "inner.example.org", "example.com", "www.example.com"}
assert hosts_from(None) == set() and hosts_from({}) == set() and hosts_from([{"host": "nie-lista"}]) == set()
print("test_caddyhosts: OK")
