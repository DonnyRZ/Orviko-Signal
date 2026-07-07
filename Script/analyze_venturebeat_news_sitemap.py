import json
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.error import HTTPError


NEWS_SITEMAP_URL = "https://venturebeat.com/news-sitemap.xml"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\VentureBeat")
XML_NAMESPACES = {
    "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "news": "http://www.google.com/schemas/sitemap-news/0.9",
}


def fetch_response(url: str) -> dict:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/138.0.0.0 Safari/537.36"
            )
        },
    )
    context = ssl.create_default_context()
    try:
        with urllib.request.urlopen(request, timeout=60, context=context) as response:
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


def inspect_news_sitemap() -> dict:
    response = fetch_response(NEWS_SITEMAP_URL)
    text = response["body"].decode("utf-8", errors="replace")
    result = {
        "url": NEWS_SITEMAP_URL,
        "status": response["status"],
        "final_url": response["final_url"],
        "content_type": response["headers"].get("Content-Type", ""),
        "body_length": len(response["body"]),
        "body_preview": text[:500],
        "error": response["error"],
    }

    if not isinstance(response["status"], int) or not (200 <= response["status"] < 300):
        return result

    try:
        root = ET.fromstring(text)
        result["root_tag"] = root.tag
        urls = root.findall("sm:url", XML_NAMESPACES)
        result["url_count"] = len(urls)
        samples = []
        publication_names = {}
        for node in urls[:20]:
            publication = node.find("news:news", XML_NAMESPACES)
            pub_name = ""
            pub_lang = ""
            title = ""
            pub_date = ""
            if publication is not None:
                pub_name = (
                    publication.findtext("news:publication/news:name", default="", namespaces=XML_NAMESPACES) or ""
                ).strip()
                pub_lang = (
                    publication.findtext("news:publication/news:language", default="", namespaces=XML_NAMESPACES)
                    or ""
                ).strip()
                title = (publication.findtext("news:title", default="", namespaces=XML_NAMESPACES) or "").strip()
                pub_date = (
                    publication.findtext("news:publication_date", default="", namespaces=XML_NAMESPACES) or ""
                ).strip()
                if pub_name:
                    publication_names[pub_name] = publication_names.get(pub_name, 0) + 1
            samples.append(
                {
                    "loc": (node.findtext("sm:loc", default="", namespaces=XML_NAMESPACES) or "").strip(),
                    "publication_name": pub_name,
                    "publication_language": pub_lang,
                    "publication_date": pub_date,
                    "title": title,
                }
            )
        result["sample_articles"] = samples
        result["publication_name_counts"] = publication_names
    except Exception as exc:
        result["parse_error"] = str(exc)

    return result


def build_markdown(result: dict) -> str:
    lines = [
        "# VentureBeat - News Sitemap",
        "",
        "## Sumber",
        "",
        f"- `{NEWS_SITEMAP_URL}`",
        "",
        "## Hasil Pemeriksaan",
        "",
        f"- Status: `{result['status']}`",
        f"- Final URL: `{result['final_url']}`",
        f"- Content-Type: `{result['content_type']}`",
        f"- Body length: `{result['body_length']}` byte",
    ]

    if result.get("root_tag"):
        lines.append(f"- Root tag: `{result['root_tag']}`")
    if result.get("url_count") is not None:
        lines.append(f"- Jumlah URL berita: `{result['url_count']}`")
    if result.get("error"):
        lines.append(f"- Error: `{result['error']}`")
    if result.get("parse_error"):
        lines.append(f"- Parse error: `{result['parse_error']}`")
    if result.get("publication_name_counts"):
        lines.append("- Publication name yang terlihat di sampel:")
        for name, count in sorted(result["publication_name_counts"].items()):
            lines.append(f"  - `{name}` -> `{count}` item sampel")

    if result.get("sample_articles"):
        lines.extend(["", "## Sampel Artikel", ""])
        for item in result["sample_articles"]:
            lines.append(
                f"- `{item['publication_date']}` | `{item['title']}` | `{item['loc']}` | pub=`{item['publication_name']}` | lang=`{item['publication_language']}`"
            )

    lines.extend(["", "## Preview Response", "", "```text", result["body_preview"], "```", ""])
    lines.extend(
        [
            "## Kesimpulan Awal",
            "",
            "- Dokumen ini memeriksa apakah `news-sitemap.xml` VentureBeat bisa dipakai langsung untuk discovery berita terbaru.",
            "- Jika sitemap ini valid, ia bisa menjadi jalur discovery yang lebih stabil dibanding homepage biasa.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    result = inspect_news_sitemap()
    (OUTPUT_DIR / "News-Sitemap.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "News-Sitemap.md").write_text(
        build_markdown(result),
        encoding="utf-8",
    )
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
