import json
import re
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path


HOME_URL = "https://arstechnica.com/"
FEED_CANDIDATES = [
    "https://feeds.arstechnica.com/arstechnica/index",
    "https://arstechnica.com/feed/",
    "https://arstechnica.com/rss/",
    "https://arstechnica.com/feed",
]
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\Ars Technica")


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


def fetch_response(url: str) -> tuple[int, str, str, bytes]:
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
    with urllib.request.urlopen(request, timeout=30, context=context) as response:
        return (
            response.status,
            response.geturl(),
            response.headers.get("Content-Type", ""),
            response.read(),
        )


def absolute_url(base: str, maybe_relative: str) -> str:
    if maybe_relative.startswith("http://") or maybe_relative.startswith("https://"):
        return maybe_relative
    return urllib.request.urljoin(base, maybe_relative)


def inspect_homepage() -> dict:
    status, final_url, content_type, body = fetch_response(HOME_URL)
    html_text = body.decode("utf-8", errors="replace")
    parser = AlternateFeedParser()
    parser.feed(html_text)
    canonical_match = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']', html_text, flags=re.I)
    return {
        "url": HOME_URL,
        "status": status,
        "final_url": final_url,
        "content_type": content_type,
        "body_length": len(body),
        "alternate_links": parser.alternates,
        "canonical": canonical_match.group(1) if canonical_match else "",
    }


def inspect_feed(url: str) -> dict:
    try:
        status, final_url, content_type, body = fetch_response(url)
        xml_text = body.decode("utf-8", errors="replace")
        root = ET.fromstring(xml_text)
        tag = root.tag
        if tag.endswith("rss"):
            items = root.findall("./channel/item")
        elif tag.endswith("feed"):
            atom_ns = {"a": "http://www.w3.org/2005/Atom"}
            items = root.findall("a:entry", atom_ns)
        else:
            items = []
        sample_titles = []
        for item in items[:5]:
            title = item.findtext("title") or item.findtext("{http://www.w3.org/2005/Atom}title") or ""
            sample_titles.append(title.strip())
        return {
            "url": url,
            "status": status,
            "final_url": final_url,
            "content_type": content_type,
            "root_tag": tag,
            "item_count_visible": len(items),
            "sample_titles": sample_titles,
        }
    except Exception as exc:
        return {
            "url": url,
            "status": "error",
            "error": str(exc),
        }


def build_markdown(homepage: dict, feeds: list[dict]) -> str:
    lines = [
        "# Ars Technica - RSS",
        "",
        "## Sumber",
        "",
        f"- Homepage: `{HOME_URL}`",
        "",
        "## Hasil Pemeriksaan Homepage",
        "",
    ]

    if homepage["canonical"]:
        lines.append(f"- Canonical homepage: `{homepage['canonical']}`")
    else:
        lines.append("- Canonical homepage tidak terdeteksi saat audit.")
    lines.append(f"- Status HTTP homepage: `{homepage['status']}`")
    lines.append(f"- Final URL homepage: `{homepage['final_url']}`")
    lines.append(f"- Content-Type homepage: `{homepage['content_type']}`")
    lines.append(f"- Ukuran body homepage: `{homepage['body_length']}` byte")

    if homepage["alternate_links"]:
        lines.append("- Alternate link yang mengarah ke feed:")
        for link in homepage["alternate_links"]:
            href = absolute_url(HOME_URL, link.get("href", ""))
            lines.append(
                f"  - rel=`{link.get('rel', '')}` | type=`{link.get('type', '')}` | href=`{href}` | title=`{link.get('title', '')}`"
            )
    else:
        lines.append("- Tidak ditemukan deklarasi feed yang jelas di tag `<link rel=\"alternate\">` homepage.")

    lines.extend(["", "## Hasil Pemeriksaan Endpoint Kandidat", ""])
    for feed in feeds:
        lines.append(f"### `{feed['url']}`")
        lines.append("")
        if feed.get("status") == "error":
            lines.append(f"- Status: `error`")
            lines.append(f"- Error: `{feed['error']}`")
        else:
            lines.append(f"- Status HTTP: `{feed['status']}`")
            lines.append(f"- Final URL: `{feed.get('final_url', '')}`")
            lines.append(f"- Content-Type: `{feed.get('content_type', '')}`")
            lines.append(f"- Root tag: `{feed.get('root_tag', '')}`")
            lines.append(f"- Jumlah item yang terlihat: `{feed.get('item_count_visible', 0)}`")
            if feed.get("sample_titles"):
                lines.append("- Contoh judul:")
                for title in feed["sample_titles"]:
                    lines.append(f"  - `{title}`")
        lines.append("")

    lines.extend(
        [
            "## Kesimpulan Awal",
            "",
            "- Dokumen ini baru memeriksa apakah Ars Technica memiliki feed discovery yang bisa dipakai.",
            "- Hasil homepage harus dibaca hati-hati jika response homepage tidak benar-benar memberikan HTML normal.",
            "- Keputusan final tentang feed utama akan ditentukan dari endpoint yang benar-benar hidup dan konsisten.",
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
