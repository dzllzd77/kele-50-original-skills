"""Selftest for kele_orig_67_link_triage: 章节/红线检查 + 链接去重逻辑断言。"""
import pathlib, re
from urllib.parse import urlparse, parse_qsl, urlencode, urlunparse

here = pathlib.Path(__file__).parent
text = (here / "SKILL.md").read_text(encoding="utf-8")
for sec in ["用途", "输入", "步骤", "输出", "红线"]:
    assert sec in text, f"missing section {sec}"
assert "不编造" in text and "不外传" in text
assert not re.search(r"(sk-[A-Za-z0-9]{10,}|AKIA[0-9A-Z]{16}|-----BEGIN)", text), "secret-like content"

TRACKING = {"utm_source", "utm_medium", "utm_campaign", "spm", "from"}

def normalize(url: str) -> str:
    p = urlparse(url.strip())
    q = [(k, v) for k, v in parse_qsl(p.query) if k not in TRACKING]
    path = p.path.rstrip("/") or "/"
    return urlunparse((p.scheme.lower(), p.netloc.lower(), path, "", urlencode(q), ""))

def dedup(urls):
    seen, out = {}, []
    for u in urls:
        n = normalize(u)
        if n in seen:
            seen[n] += 1
        else:
            seen[n] = 1
            out.append(n)
    return out, seen

urls = [
    "https://Example.com/a/?utm_source=x",
    "https://example.com/a",
    "https://example.com/b?id=1&utm_medium=y",
    "https://example.com/b?id=2",
]
uniq, counts = dedup(urls)
assert uniq == ["https://example.com/a", "https://example.com/b?id=1", "https://example.com/b?id=2"], uniq
assert counts["https://example.com/a"] == 2
print("PASS kele_orig_67_link_triage")
