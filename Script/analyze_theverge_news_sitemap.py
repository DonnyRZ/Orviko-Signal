import json
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path


NEWS_SITEMAP_URL = "https://www.theverge.com/sitemaps/google_news"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\The Verge")
NS = {
    "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "news": "http://www.google.com/schemas/sitemap-news/0.9",
}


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


def inspect_news_sitemap() -> dict:
    xml_text = fetch_text(NEWS_SITEMAP_URL)
    root = ET.fromstring(xml_text)
    items = []
    for url_node in root.findall("sm:url", NS):
        items.append(
            {
                "loc": (url_node.findtext("sm:loc", default="", namespaces=NS) or "").strip(),
                "publication_name": (
                    url_node.findtext(
                        "news:news/news:publication/news:name",
                        default="",
                        namespaces=NS,
                    )
                    or ""
                ).strip(),
                "language": (
                    url_node.findtext(
                        "news:news/news:publication/news:language",
                        default="",
                        namespaces=NS,
                    )
                    or ""
                ).strip(),
                "publication_date": (
                    url_node.findtext(
                        "news:news/news:publication_date",
                        default="",
                        namespaces=NS,
                    )
                    or ""
                ).strip(),
                "title": (
                    url_node.findtext("news:news/news:title", default="", namespaces=NS)
                    or ""
                ).strip(),
            }
        )

    return {
        "url": NEWS_SITEMAP_URL,
        "root_tag": root.tag,
        "entry_count": len(items),
        "items": items,
    }


def build_markdown(data: dict) -> str:
    lines = [
        "# The Verge - News Sitemap",
        "",
        "## Sumber",
        "",
        f"- `{data['url']}`",
        "",
        "## Hasil Pemeriksaan",
        "",
        "- News sitemap tersedia dan dapat diakses.",
        f"- Root tag: `{data['root_tag']}`",
        f"- Jumlah entry yang terlihat saat audit: `{data['entry_count']}`",
        "",
        "## Field yang Tersedia per Entry",
        "",
        "- `loc`",
        "- `news:name`",
        "- `news:language`",
        "- `news:publication_date`",
        "- `news:title`",
        "",
        "## Contoh Entry",
        "",
    ]

    for item in data["items"][:5]:
        lines.append(f"- `{item['title']}`")
        lines.append(f"  - URL: `{item['loc']}`")
        lines.append(f"  - Publication: `{item['publication_name']}`")
        lines.append(f"  - Language: `{item['language']}`")
        lines.append(f"  - Publication date: `{item['publication_date']}`")

    lines.extend(
        [
            "",
            "## Kesimpulan Awal",
            "",
            "- Endpoint `google_news` The Verge memang berfungsi sebagai news sitemap langsung.",
            "- News sitemap ini layak dijadikan salah satu jalur discovery artikel news.",
            "- Keputusan final discovery utama akan dipadukan dengan hasil audit feed dan sitemap indeks.",
        ]
    )

    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = inspect_news_sitemap()
    (OUTPUT_DIR / "News-Sitemap.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "News-Sitemap.md").write_text(
        build_markdown(data),
        encoding="utf-8",
    )
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
