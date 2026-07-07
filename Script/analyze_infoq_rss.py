import json
import re
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError


HOME_URL = "https://www.infoq.com/"
FEED_CANDIDATES = [
    "https://www.infoq.com/feed/",
    "https://www.infoq.com/rss/",
    "https://www.infoq.com/news/rss",
    "https://www.infoq.com/feed",
]
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\InfoQ")


class AlternateFeedParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.alternates = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "link":
            return
        attrs_dict = dict(attrs)
        rel = attrs_dict.get("rel", "").lower()
        feed_type = attrs_dict.get("type", "").lower()
        if "alternate" in rel and ("rss" in feed_type or "atom" in feed_type or "xml" in feed_type):
            self.alternates.append(attrs_dict)


def fetch_response(url: str) -> dict:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/138.0 Safari/537.36"
            )
        },
    )
    context = ssl.create_default_context()
    try:
        with urllib.request.urlopen(request, timeout=30, context=context) as response:
            return {
                "status": response.status,
                "final_url": response.geturl(),
                "headers": {key: value for key, value in response.headers.items()},
                "body": response.read(),
                "error": "",
            }
    except HTTPError as exc:
        return {
            "status": exc.code,
            "final_url": exc.geturl(),
            "headers": {key: value for key, value in exc.headers.items()},
            "body": exc.read(),
            "error": str(exc),
        }
    except Exception as exc:
        return {
            "status": "error",
            "final_url": "",
            "headers": {},
            "body": b"",
            "error": str(exc),
        }


def absolute_url(base: str, maybe_relative: str) -> str:
    if maybe_relative.startswith("http://") or maybe_relative.startswith("https://"):
        return maybe_relative
    return urllib.request.urljoin(base, maybe_relative)


def inspect_homepage() -> dict:
    response = fetch_response(HOME_URL)
    html_text = response["body"].decode("utf-8", errors="replace")
    parser = AlternateFeedParser()
    parser.feed(html_text)
    canonical_match = re.search(
        r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']',
        html_text,
        flags=re.I,
    )
    return {
        "url": HOME_URL,
        "status": response["status"],
        "final_url": response["final_url"],
        "content_type": response["headers"].get("Content-Type", ""),
        "body_length": len(response["body"]),
        "alternate_links": parser.alternates,
        "canonical": canonical_match.group(1) if canonical_match else "",
        "body_preview": html_text[:500],
        "error": response["error"],
    }


def inspect_feed(url: str) -> dict:
    response = fetch_response(url)
    body_text = response["body"].decode("utf-8", errors="replace")
    result = {
        "url": url,
        "status": response["status"],
        "final_url": response["final_url"],
        "content_type": response["headers"].get("Content-Type", ""),
        "body_length": len(response["body"]),
        "body_preview": body_text[:300],
        "error": response["error"],
    }
    if isinstance(response["status"], int) and 200 <= response["status"] < 300:
        try:
            root = ET.fromstring(body_text)
            result["root_tag"] = root.tag
            if root.tag.endswith("rss"):
                items = root.findall("./channel/item")
            elif root.tag.endswith("feed"):
                atom_ns = {"a": "http://www.w3.org/2005/Atom"}
                items = root.findall("a:entry", atom_ns)
            else:
                items = []
            sample_titles = []
            for item in items[:5]:
                title = item.findtext("title") or item.findtext("{http://www.w3.org/2005/Atom}title") or ""
                sample_titles.append(title.strip())
            result["item_count_visible"] = len(items)
            result["sample_titles"] = sample_titles
        except Exception as exc:
            result["parse_error"] = str(exc)
    return result


def build_markdown(homepage: dict, feeds: list[dict]) -> str:
    lines = [
        "# InfoQ - RSS",
        "",
        "## Sumber",
        "",
        f"- Homepage: `{HOME_URL}`",
        "",
        "## Hasil Pemeriksaan Homepage",
        "",
        f"- Status HTTP homepage: `{homepage['status']}`",
        f"- Final URL homepage: `{homepage['final_url']}`",
        f"- Content-Type homepage: `{homepage['content_type']}`",
        f"- Ukuran body homepage: `{homepage['body_length']}` byte",
    ]

    if homepage["canonical"]:
        lines.append(f"- Canonical homepage: `{homepage['canonical']}`")
    else:
        lines.append("- Canonical homepage tidak terdeteksi saat audit.")

    if homepage["alternate_links"]:
        lines.append("- Alternate link yang mengarah ke feed:")
        for link in homepage["alternate_links"]:
            href = absolute_url(HOME_URL, link.get("href", ""))
            lines.append(
                f"  - rel=`{link.get('rel', '')}` | type=`{link.get('type', '')}` | href=`{href}` | title=`{link.get('title', '')}`"
            )
    else:
        lines.append("- Tidak ditemukan deklarasi feed yang jelas di tag `<link rel=\"alternate\">` homepage.")

    lines.extend(["", "## Homepage Preview", "", "```text", homepage["body_preview"], "```", ""])
    lines.extend(["## Hasil Pemeriksaan Endpoint Kandidat", ""])

    for feed in feeds:
        lines.append(f"### `{feed['url']}`")
        lines.append("")
        lines.append(f"- Status: `{feed['status']}`")
        lines.append(f"- Final URL: `{feed['final_url']}`")
        lines.append(f"- Content-Type: `{feed['content_type']}`")
        lines.append(f"- Body length: `{feed['body_length']}` byte")
        if feed.get("root_tag"):
            lines.append(f"- Root tag: `{feed['root_tag']}`")
        if feed.get("item_count_visible") is not None:
            lines.append(f"- Jumlah item yang terlihat: `{feed['item_count_visible']}`")
        if feed.get("sample_titles"):
            lines.append("- Contoh judul:")
            for title in feed["sample_titles"]:
                lines.append(f"  - `{title}`")
        if feed.get("parse_error"):
            lines.append(f"- Parse error: `{feed['parse_error']}`")
        if feed.get("error"):
            lines.append(f"- Error: `{feed['error']}`")
        lines.append("- Preview:")
        lines.append("```text")
        lines.append(feed["body_preview"])
        lines.append("```")
        lines.append("")

    lines.extend(
        [
            "## Kesimpulan Awal",
            "",
            "- Dokumen ini memeriksa apakah InfoQ memiliki feed discovery yang benar-benar bisa dipakai.",
            "- Jika homepage atau feed balas challenge/human verification, hasilnya harus dibaca sebagai keterbatasan akses, bukan otomatis berarti feed tidak ada.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    homepage = inspect_homepage()
    feeds = [inspect_feed(url) for url in FEED_CANDIDATES]

    (OUTPUT_DIR / "RSS.json").write_text(
        json.dumps({"homepage": homepage, "feeds": feeds}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "RSS.md").write_text(
        build_markdown(homepage, feeds),
        encoding="utf-8",
    )

    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
