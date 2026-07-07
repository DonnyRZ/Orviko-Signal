import csv
import html
import json
import re
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError


FEED_URL = "https://news.dailysocial.id/post/category/tech-business/feed/"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\DailySocial")


class HeadParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.meta = []
        self.links = []
        self.title = ""
        self._in_title = False
        self.json_ld_blocks = []
        self._capture_json_ld = False
        self._json_ld_parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        if tag == "meta":
            self.meta.append(attrs_dict)
        elif tag == "link":
            self.links.append(attrs_dict)
        elif tag == "title":
            self._in_title = True
        elif tag == "script":
            script_type = attrs_dict.get("type", "").lower()
            if "ld+json" in script_type:
                self._capture_json_ld = True
                self._json_ld_parts = []

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._capture_json_ld:
            joined = "".join(self._json_ld_parts).strip()
            if joined:
                self.json_ld_blocks.append(joined)
            self._capture_json_ld = False
            self._json_ld_parts = []

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._capture_json_ld:
            self._json_ld_parts.append(data)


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


def decode_text(body: bytes, fallback: str = "utf-8") -> str:
    for encoding in (fallback, "utf-8", "windows-1252", "iso-8859-1"):
        try:
            return body.decode(encoding)
        except UnicodeDecodeError:
            continue
    return body.decode("utf-8", errors="replace")


def fetch_text(url: str) -> str:
    response = fetch_response(url)
    if not isinstance(response["status"], int) or not (200 <= response["status"] < 300):
        raise RuntimeError(f"Failed to fetch {url}: {response['status']} {response['error']}")
    content_type = response["headers"].get("Content-Type", "")
    match = re.search(r"charset=([^\s;]+)", content_type, flags=re.I)
    preferred = match.group(1).strip() if match else "utf-8"
    return decode_text(response["body"], preferred)


def extract_head_html(html_text: str) -> str:
    match = re.search(r"<head\b[^>]*>(.*?)</head>", html_text, flags=re.I | re.S)
    if match:
        return match.group(1)
    return html_text


def extract_feed_items(xml_text: str, limit: int = 20) -> list[dict]:
    root = ET.fromstring(xml_text)
    items = []
    for index, item in enumerate(root.findall("./channel/item"), start=1):
        items.append(
            {
                "index": index,
                "title": html.unescape((item.findtext("title", default="") or "").strip()),
                "link": (item.findtext("link", default="") or "").strip(),
                "pub_date": (item.findtext("pubDate", default="") or "").strip(),
            }
        )
        if len(items) >= limit:
            break
    return items


def find_meta(meta_list: list[dict], key: str, value: str) -> str:
    for meta in meta_list:
        if meta.get(key, "").strip().lower() == value.lower():
            return meta.get("content", "").strip()
    return ""


def find_canonical(links: list[dict]) -> str:
    for link in links:
        rel = link.get("rel", "")
        rel_tokens = {token.strip().lower() for token in rel.split()}
        if "canonical" in rel_tokens:
            return link.get("href", "").strip()
    return ""


def strip_tags(value: str) -> str:
    no_tags = re.sub(r"<[^>]+>", " ", value)
    return html.unescape(re.sub(r"\s+", " ", no_tags)).strip()


def extract_article_scope(html_text: str) -> str:
    for pattern in (r"<article\b.*?</article>", r"<main\b.*?</main>", r"<body\b.*?</body>"):
        match = re.search(pattern, html_text, flags=re.I | re.S)
        if match:
            return match.group(0)
    return html_text


def is_meaningful_paragraph(text: str) -> bool:
    return len(text) >= 40 and text.count(" ") >= 5


def extract_article_paragraphs(html_text: str) -> tuple[list[str], list[str]]:
    scope = extract_article_scope(html_text)
    paragraphs = re.findall(r"<p\b[^>]*>(.*?)</p>", scope, flags=re.I | re.S)
    cleaned = [strip_tags(item) for item in paragraphs]
    cleaned = [item for item in cleaned if item]
    meaningful = [item for item in cleaned if is_meaningful_paragraph(item)]
    return cleaned, meaningful


def parse_json_ld(blocks: list[str]) -> list[dict]:
    parsed = []
    for raw in blocks:
        try:
            parsed.append(json.loads(raw))
        except json.JSONDecodeError:
            continue
    return parsed


def flatten_json_ld(nodes) -> list[dict]:
    results = []
    if isinstance(nodes, dict):
        if "@graph" in nodes and isinstance(nodes["@graph"], list):
            for item in nodes["@graph"]:
                if isinstance(item, dict):
                    results.append(item)
        else:
            results.append(nodes)
    elif isinstance(nodes, list):
        for item in nodes:
            results.extend(flatten_json_ld(item))
    return results


def is_article_type(value) -> bool:
    valid_types = {"NewsArticle", "Article", "BlogPosting", "ReportageNewsArticle"}
    if isinstance(value, str):
        return value in valid_types
    if isinstance(value, list):
        return any(isinstance(item, str) and item in valid_types for item in value)
    return False


def audit_article(sample: dict) -> dict:
    response = fetch_response(sample["link"])
    content_type = response["headers"].get("Content-Type", "")
    match = re.search(r"charset=([^\s;]+)", content_type, flags=re.I)
    preferred = match.group(1).strip() if match else "utf-8"
    html_text = decode_text(response["body"], preferred)

    parser = HeadParser()
    parser.feed(extract_head_html(html_text))

    canonical_url = find_canonical(parser.links)
    og_title = find_meta(parser.meta, "property", "og:title")
    twitter_title = find_meta(parser.meta, "name", "twitter:title")
    meta_description = find_meta(parser.meta, "name", "description")
    published_at_meta = find_meta(parser.meta, "property", "article:published_time")
    og_image = find_meta(parser.meta, "property", "og:image")

    raw_paragraphs, meaningful_paragraphs = extract_article_paragraphs(html_text)
    json_ld_raw = parse_json_ld(parser.json_ld_blocks)
    json_ld_nodes = []
    for item in json_ld_raw:
        json_ld_nodes.extend(flatten_json_ld(item))
    article_nodes = [node for node in json_ld_nodes if is_article_type(node.get("@type"))]

    published_at_json_ld = ""
    headline_json_ld = ""
    image_json_ld = ""
    for node in article_nodes:
        if not published_at_json_ld:
            published_at_json_ld = str(node.get("datePublished", "")).strip()
        if not headline_json_ld:
            headline_json_ld = str(node.get("headline", "")).strip()
        if not image_json_ld:
            image_value = node.get("image", "")
            if isinstance(image_value, str):
                image_json_ld = image_value.strip()
            elif isinstance(image_value, list) and image_value:
                first = image_value[0]
                if isinstance(first, str):
                    image_json_ld = first.strip()
                elif isinstance(first, dict):
                    image_json_ld = str(first.get("url", "")).strip()
            elif isinstance(image_value, dict):
                image_json_ld = str(image_value.get("url", "")).strip()

    return {
        "index": sample["index"],
        "feed_title": sample["title"],
        "feed_pub_date": sample["pub_date"],
        "url": sample["link"],
        "request_status": response["status"],
        "request_error": response["error"],
        "field_availability": {
            "canonical_url": bool(canonical_url),
            "title_tag": bool(parser.title.strip()),
            "og_title": bool(og_title),
            "twitter_title": bool(twitter_title),
            "meta_description": bool(meta_description),
            "published_at_meta": bool(published_at_meta),
            "json_ld_present": bool(parser.json_ld_blocks),
            "news_article_json_ld": bool(article_nodes),
            "og_image": bool(og_image),
            "article_paragraphs_in_initial_html": bool(meaningful_paragraphs),
        },
        "values": {
            "canonical_url": canonical_url,
            "title_tag": parser.title.strip(),
            "og_title": og_title,
            "twitter_title": twitter_title,
            "meta_description": meta_description,
            "published_at_meta": published_at_meta,
            "published_at_json_ld": published_at_json_ld,
            "headline_json_ld": headline_json_ld,
            "og_image": og_image,
            "image_json_ld": image_json_ld,
        },
        "article_paragraph_count": len(raw_paragraphs),
        "article_paragraph_meaningful_count": len(meaningful_paragraphs),
        "article_paragraph_samples": meaningful_paragraphs[:3],
    }


def write_csv(audits: list[dict], path: Path) -> None:
    fieldnames = [
        "index",
        "url",
        "request_status",
        "canonical_url",
        "title_tag",
        "og_title",
        "twitter_title",
        "meta_description",
        "published_at_meta",
        "json_ld_present",
        "news_article_json_ld",
        "og_image",
        "article_paragraphs_in_initial_html",
        "article_paragraph_meaningful_count",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for audit in audits:
            availability = audit["field_availability"]
            writer.writerow(
                {
                    "index": audit["index"],
                    "url": audit["url"],
                    "request_status": audit["request_status"],
                    "canonical_url": availability["canonical_url"],
                    "title_tag": availability["title_tag"],
                    "og_title": availability["og_title"],
                    "twitter_title": availability["twitter_title"],
                    "meta_description": availability["meta_description"],
                    "published_at_meta": availability["published_at_meta"],
                    "json_ld_present": availability["json_ld_present"],
                    "news_article_json_ld": availability["news_article_json_ld"],
                    "og_image": availability["og_image"],
                    "article_paragraphs_in_initial_html": availability["article_paragraphs_in_initial_html"],
                    "article_paragraph_meaningful_count": audit["article_paragraph_meaningful_count"],
                }
            )


def build_markdown(samples: list[dict], audits: list[dict]) -> str:
    total = len(audits)
    summary = {}
    for field in [
        "canonical_url",
        "title_tag",
        "og_title",
        "twitter_title",
        "meta_description",
        "published_at_meta",
        "json_ld_present",
        "news_article_json_ld",
        "og_image",
        "article_paragraphs_in_initial_html",
    ]:
        summary[field] = sum(1 for audit in audits if audit["field_availability"][field])

    lines = [
        "# DailySocial - Article Page Audit",
        "",
        "## Sumber Audit",
        "",
        f"- Feed sumber: `{FEED_URL}`",
        f"- Jumlah artikel yang diaudit: `{total}`",
        "",
        "## Ringkasan Ketersediaan Field",
        "",
    ]

    for field, count in summary.items():
        lines.append(f"- `{field}`: `{count}/{total}` artikel")

    lines.extend(["", "## Sampel Artikel dari Feed", ""])
    for sample in samples[:10]:
        lines.append(f"- `{sample['pub_date']}` | `{sample['title']}` | `{sample['link']}`")

    lines.extend(["", "## Detail Audit per Artikel", ""])
    for audit in audits:
        lines.append(f"### Artikel {audit['index']}")
        lines.append("")
        lines.append(f"- URL: `{audit['url']}`")
        lines.append(f"- Feed title: `{audit['feed_title']}`")
        lines.append(f"- Feed pubDate: `{audit['feed_pub_date']}`")
        lines.append(f"- HTTP status: `{audit['request_status']}`")
        if audit["request_error"]:
            lines.append(f"- Error: `{audit['request_error']}`")
        for field, value in audit["field_availability"].items():
            lines.append(f"- `{field}`: `{value}`")
        lines.append(f"- Jumlah paragraf bermakna: `{audit['article_paragraph_meaningful_count']}`")
        if audit["values"]["published_at_json_ld"]:
            lines.append(f"- `published_at_json_ld`: `{audit['values']['published_at_json_ld']}`")
        if audit["values"]["canonical_url"]:
            lines.append(f"- `canonical_url`: `{audit['values']['canonical_url']}`")
        if audit["values"]["title_tag"]:
            lines.append(f"- `title_tag`: `{audit['values']['title_tag']}`")
        if audit["values"]["og_title"]:
            lines.append(f"- `og_title`: `{audit['values']['og_title']}`")
        if audit["values"]["twitter_title"]:
            lines.append(f"- `twitter_title`: `{audit['values']['twitter_title']}`")
        if audit["values"]["meta_description"]:
            lines.append(f"- `meta_description`: `{audit['values']['meta_description']}`")
        if audit["values"]["og_image"]:
            lines.append(f"- `og_image`: `{audit['values']['og_image']}`")
        if audit["article_paragraph_samples"]:
            lines.append("- Sampel paragraf:")
            for paragraph in audit["article_paragraph_samples"]:
                lines.append(f"  - `{paragraph}`")
        lines.append("")

    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    feed_text = fetch_text(FEED_URL)
    samples = extract_feed_items(feed_text, limit=20)
    audits = [audit_article(sample) for sample in samples]

    (OUTPUT_DIR / "Feed-Article-Audit.json").write_text(
        json.dumps({"feed_url": FEED_URL, "samples": samples, "audits": audits}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    write_csv(audits, OUTPUT_DIR / "Feed-Article-Audit.csv")
    (OUTPUT_DIR / "Article-Page.md").write_text(
        build_markdown(samples, audits),
        encoding="utf-8",
    )

    print(f"Audited {len(audits)} articles from {FEED_URL}")
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
