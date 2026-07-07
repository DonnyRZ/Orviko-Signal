import json
import re
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path


HOME_URL = "https://techcrunch.com/"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\TechCrunch")
COMMON_FEED_CANDIDATES = [
    "https://techcrunch.com/feed/",
    "https://techcrunch.com/feed",
    "https://techcrunch.com/rss",
    "https://techcrunch.com/rss/",
]


class HomepageParser(HTMLParser):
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
                "Chrome/138.0.0.0 Safari/537.36"
            )
        },
    )
    context = ssl.create_default_context()
    with urllib.request.urlopen(request, timeout=30, context=context) as response:
        return {
            "status": response.status,
            "final_url": response.geturl(),
            "headers": dict(response.headers.items()),
            "body": response.read(),
        }


def absolute_url(base: str, maybe_relative: str) -> str:
    return urllib.request.urljoin(base, maybe_relative)


def inspect_homepage() -> dict:
    response = fetch_response(HOME_URL)
    html_text = response["body"].decode("utf-8", errors="replace")
    parser = HomepageParser()
    parser.feed(html_text)
    title_match = re.search(r"<title>(.*?)</title>", html_text, flags=re.I | re.S)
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
        "title": " ".join(title_match.group(1).split()) if title_match else "",
        "canonical": canonical_match.group(1) if canonical_match else "",
        "alternate_links": parser.alternates,
        "body_preview": html_text[:1000],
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
        "body_preview": body_text[:800],
    }

    root = ET.fromstring(body_text)
    items = root.findall("./channel/item")
    result["root_tag"] = root.tag
    result["item_count_visible"] = len(items)
    result["sample_items"] = [
        {
            "title": (item.findtext("title", default="") or "").strip(),
            "link": (item.findtext("link", default="") or "").strip(),
            "pubDate": (item.findtext("pubDate", default="") or "").strip(),
        }
        for item in items[:10]
    ]
    return result


def build_markdown(homepage: dict, feeds: list[dict]) -> str:
    lines = [
        "# TechCrunch - RSS",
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
        f"- Title homepage: `{homepage['title']}`",
        f"- Canonical homepage: `{homepage['canonical']}`",
    ]

    if homepage["alternate_links"]:
        lines.append("- Alternate link yang mengarah ke feed:")
        for link in homepage["alternate_links"]:
            href = absolute_url(HOME_URL, link.get("href", ""))
            lines.append(
                f"  - rel=`{link.get('rel', '')}` | type=`{link.get('type', '')}` | href=`{href}` | title=`{link.get('title', '')}`"
            )
    else:
        lines.append("- Tidak ditemukan deklarasi feed yang jelas di homepage.")

    lines.extend(["", "## Homepage Preview", "", "```text", homepage["body_preview"], "```", ""])
    lines.extend(["## Hasil Pemeriksaan Endpoint Kandidat", ""])

    for feed in feeds:
        lines.append(f"### `{feed['url']}`")
        lines.append("")
        lines.append(f"- Status: `{feed['status']}`")
        lines.append(f"- Final URL: `{feed['final_url']}`")
        lines.append(f"- Content-Type: `{feed['content_type']}`")
        lines.append(f"- Body length: `{feed['body_length']}` byte")
        lines.append(f"- Root tag: `{feed['root_tag']}`")
        lines.append(f"- Jumlah item yang terlihat: `{feed['item_count_visible']}`")
        lines.append("- Sampel item:")
        for item in feed["sample_items"]:
            lines.append(f"  - `{item['pubDate']}` | `{item['title']}` | `{item['link']}`")
        lines.append("- Preview:")
        lines.append("```text")
        lines.append(feed["body_preview"])
        lines.append("```")
        lines.append("")

    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    homepage = inspect_homepage()

    candidate_urls = list(COMMON_FEED_CANDIDATES)
    for link in homepage["alternate_links"]:
        href = absolute_url(HOME_URL, link.get("href", "").strip())
        if href and href not in candidate_urls:
            candidate_urls.append(href)

    feeds = []
    seen = set()
    for url in candidate_urls:
        if url in seen:
            continue
        seen.add(url)
        try:
            feeds.append(inspect_feed(url))
        except Exception:
            continue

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
