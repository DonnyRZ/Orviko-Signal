import json
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path


HOMEPAGE_URL = "https://www.theverge.com/"
CANDIDATE_FEEDS = [
    "https://www.theverge.com/rss/index.xml",
    "https://www.theverge.com/rss/index.rss",
    "https://www.theverge.com/rss",
    "https://www.theverge.com/atom.xml",
]
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\The Verge")


class AlternateLinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.alternate_links = []

    def handle_starttag(self, tag, attrs):
        if tag != "link":
            return
        attrs_dict = dict(attrs)
        if attrs_dict.get("rel", "").lower() == "alternate":
            self.alternate_links.append(attrs_dict)


def fetch_text(url: str) -> str:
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
        return response.read().decode("utf-8", errors="replace")


def inspect_homepage() -> dict:
    html_text = fetch_text(HOMEPAGE_URL)
    parser = AlternateLinkParser()
    parser.feed(html_text)
    return {
        "url": HOMEPAGE_URL,
        "alternate_links": parser.alternate_links,
    }


def inspect_feed(url: str) -> dict:
    try:
        xml_text = fetch_text(url)
    except Exception as exc:
        return {
            "url": url,
            "status": "error",
            "error": f"{type(exc).__name__}: {exc}",
        }

    try:
        root = ET.fromstring(xml_text)
    except Exception as exc:
        return {
            "url": url,
            "status": "unparseable",
            "error": f"{type(exc).__name__}: {exc}",
        }

    tag = root.tag.lower()
    feed_type = "unknown"
    entries = []

    if tag.endswith("rss"):
        feed_type = "rss"
        channel = root.find("channel")
        if channel is not None:
            for item in channel.findall("item")[:20]:
                entries.append(
                    {
                        "title": (item.findtext("title") or "").strip(),
                        "link": (item.findtext("link") or "").strip(),
                        "pubDate": (item.findtext("pubDate") or "").strip(),
                    }
                )
    elif tag.endswith("feed"):
        feed_type = "atom"
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for entry in root.findall("a:entry", ns)[:20]:
            link_el = entry.find("a:link", ns)
            entries.append(
                {
                    "title": (entry.findtext("a:title", default="", namespaces=ns) or "").strip(),
                    "link": (link_el.get("href", "").strip() if link_el is not None else ""),
                    "updated": (entry.findtext("a:updated", default="", namespaces=ns) or "").strip(),
                }
            )

    return {
        "url": url,
        "status": "ok",
        "root_tag": root.tag,
        "feed_type": feed_type,
        "entry_count_visible": len(entries),
        "entries": entries,
    }


def build_markdown(homepage: dict, feeds: list[dict]) -> str:
    ok_feeds = [feed for feed in feeds if feed["status"] == "ok"]
    lines = [
        "# The Verge - RSS",
        "",
        "## Sumber",
        "",
        f"- Homepage: `{homepage['url']}`",
    ]
    for feed in feeds:
        lines.append(f"- Kandidat feed: `{feed['url']}`")

    lines.extend(
        [
            "",
            "## Deklarasi Feed dari Homepage",
            "",
        ]
    )

    if homepage["alternate_links"]:
        for link in homepage["alternate_links"]:
            lines.append(
                f"- rel=alternate | type=`{link.get('type', '')}` | href=`{link.get('href', '')}` | title=`{link.get('title', '')}`"
            )
    else:
        lines.append("- Tidak ditemukan deklarasi `rel=alternate` yang relevan.")

    lines.extend(
        [
            "",
            "## Hasil Pemeriksaan Kandidat Feed",
            "",
        ]
    )
    for feed in feeds:
        if feed["status"] != "ok":
            lines.append(f"- `{feed['url']}` -> `{feed['status']}`")
            continue
        lines.append(
            f"- `{feed['url']}` -> type `{feed['feed_type']}`, visible entries `{feed['entry_count_visible']}`"
        )

    lines.extend(
        [
            "",
            "## Detail Feed yang Berhasil Dibaca",
            "",
        ]
    )

    if ok_feeds:
        for feed in ok_feeds:
            lines.append(f"### `{feed['url']}`")
            lines.append("")
            lines.append(f"- Tipe: `{feed['feed_type']}`")
            lines.append(f"- Root tag: `{feed['root_tag']}`")
            lines.append(f"- Jumlah entry yang terlihat saat audit: `{feed['entry_count_visible']}`")
            lines.append("")
            lines.append("Contoh entry:")
            for entry in feed["entries"][:5]:
                title = entry.get("title", "")
                link = entry.get("link", "")
                time_value = entry.get("pubDate") or entry.get("updated") or ""
                lines.append(f"- `{title}`")
                lines.append(f"  - URL: `{link}`")
                lines.append(f"  - Waktu: `{time_value}`")
            lines.append("")
    else:
        lines.append("- Belum ada feed yang berhasil dibaca.")
        lines.append("")

    lines.extend(
        [
            "## Kesimpulan Awal",
            "",
            "- Dokumen ini baru mencatat keberadaan dan bentuk feed discovery The Verge.",
            "- Penentuan apakah RSS atau Atom layak jadi discovery utama akan diputuskan setelah news sitemap dan sitemap indeks selesai diperiksa.",
        ]
    )

    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    homepage = inspect_homepage()
    feeds = [inspect_feed(url) for url in CANDIDATE_FEEDS]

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
