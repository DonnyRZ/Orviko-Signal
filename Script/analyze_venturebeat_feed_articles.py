import argparse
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


FEED_URL = "https://venturebeat.com/feed"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\VentureBeat")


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


def fetch_text(url: str) -> str:
    response = fetch_response(url)
    if not isinstance(response["status"], int) or not (200 <= response["status"] < 300):
        raise RuntimeError(f"Failed to fetch {url}: {response['status']} {response['error']}")
    return response["body"].decode("utf-8", errors="replace")


def extract_head_html(html_text: str) -> str:
    match = re.search(r"<head\b[^>]*>(.*?)</head>", html_text, flags=re.I | re.S)
    if match:
        return match.group(1)
    return html_text


def extract_feed_items(xml_text: str, limit: int | None) -> list[dict]:
    root = ET.fromstring(xml_text)
    items = []
    for index, item in enumerate(root.findall("./channel/item"), start=1):
        items.append(
            {
                "index": index,
                "title": (item.findtext("title", default="") or "").strip(),
                "link": (item.findtext("link", default="") or "").strip(),
                "pub_date": (item.findtext("pubDate", default="") or "").strip(),
            }
        )
        if limit is not None and len(items) >= limit:
            break
    return items


def find_meta(meta_list: list[dict], key: str, value: str) -> str:
    for meta in meta_list:
        if meta.get(key, "").strip().lower() == value.lower():
            return meta.get("content", "").strip()
    return ""


def find_canonical(links: list[dict]) -> str:
    for link in links:
        if link.get("rel", "").strip().lower() == "canonical":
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
    if len(text) < 40:
        return False
    if text.count(" ") < 5:
        return False
    return True


def extract_article_paragraphs(html_text: str) -> tuple[list[str], list[str]]:
    scope = extract_article_scope(html_text)
    paragraphs = re.findall(r"<p\b[^>]*>(.*?)</p>", scope, flags=re.I | re.S)
    cleaned = [strip_tags(p) for p in paragraphs]
    cleaned = [p for p in cleaned if p]
    meaningful = [p for p in cleaned if is_meaningful_paragraph(p)]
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
    if isinstance(value, str):
        return value in {"NewsArticle", "Article", "ReportageNewsArticle"}
    if isinstance(value, list):
        return any(
            isinstance(item, str) and item in {"NewsArticle", "Article", "ReportageNewsArticle"}
            for item in value
        )
    return False


def audit_article(sample: dict) -> dict:
    response = fetch_response(sample["link"])
    html_text = response["body"].decode("utf-8", errors="replace")
    blocked = not (isinstance(response["status"], int) and 200 <= response["status"] < 300)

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

    title_text = parser.title.strip()
    security_checkpoint_detected = "security checkpoint" in title_text.lower()

    return {
        "index": sample["index"],
        "feed_title": sample["title"],
        "feed_pub_date": sample["pub_date"],
        "url": sample["link"],
        "request_status": response["status"],
        "request_error": response["error"],
        "field_availability": {
            "canonical_url": bool(canonical_url),
            "title_tag": bool(title_text),
            "og_title": bool(og_title),
            "twitter_title": bool(twitter_title),
            "meta_description": bool(meta_description),
            "published_at_meta": bool(published_at_meta),
            "json_ld_present": bool(parser.json_ld_blocks),
            "news_article_json_ld": bool(article_nodes),
            "og_image": bool(og_image),
            "article_paragraphs_in_initial_html": bool(raw_paragraphs),
        },
        "extracted_values": {
            "canonical_url": canonical_url,
            "title_tag": title_text,
            "og_title": og_title,
            "twitter_title": twitter_title,
            "meta_description": meta_description,
            "published_at_meta": published_at_meta,
            "published_at_json_ld": published_at_json_ld,
            "headline_json_ld": headline_json_ld,
            "image_og": og_image,
            "image_json_ld": image_json_ld,
            "article_paragraph_count_raw": len(raw_paragraphs),
            "article_paragraph_count_meaningful": len(meaningful_paragraphs),
            "article_paragraph_samples": meaningful_paragraphs[:3],
        },
        "page_characteristics": {
            "blocked_or_checkpointed": blocked or security_checkpoint_detected,
            "security_checkpoint_detected": security_checkpoint_detected,
            "content_in_initial_html": bool(raw_paragraphs),
            "needs_javascript_for_basic_article_text": not bool(meaningful_paragraphs),
            "json_ld_block_count": len(parser.json_ld_blocks),
            "news_article_json_ld_count": len(article_nodes),
        },
    }


def build_summary(results: list[dict]) -> dict:
    keys = [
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
    ]
    consistency = {}
    for key in keys:
        count = sum(1 for row in results if row["field_availability"].get(key))
        consistency[key] = {
            "present_count": count,
            "missing_count": len(results) - count,
            "all_present": count == len(results),
        }
    blocked_count = sum(1 for row in results if row["page_characteristics"]["blocked_or_checkpointed"])
    return {
        "audited_articles": len(results),
        "blocked_or_checkpointed_count": blocked_count,
        "field_consistency": consistency,
    }


def write_outputs(results: list[dict], summary: dict) -> None:
    (OUTPUT_DIR / "Feed-Article-Audit.json").write_text(
        json.dumps({"summary": summary, "details": results}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    with (OUTPUT_DIR / "Feed-Article-Audit.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "index",
                "url",
                "request_status",
                "blocked_or_checkpointed",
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
            ]
        )
        for row in results:
            fa = row["field_availability"]
            writer.writerow(
                [
                    row["index"],
                    row["url"],
                    row["request_status"],
                    row["page_characteristics"]["blocked_or_checkpointed"],
                    fa["canonical_url"],
                    fa["title_tag"],
                    fa["og_title"],
                    fa["twitter_title"],
                    fa["meta_description"],
                    fa["published_at_meta"],
                    fa["json_ld_present"],
                    fa["news_article_json_ld"],
                    fa["og_image"],
                    fa["article_paragraphs_in_initial_html"],
                ]
            )

    lines = [
        "# VentureBeat - Feed Article Audit",
        "",
        f"- Feed source: `{FEED_URL}`",
        f"- Total audited: `{summary['audited_articles']}`",
        f"- Blocked or checkpointed: `{summary['blocked_or_checkpointed_count']}`",
        "",
        "## Field Consistency",
        "",
    ]
    for key, value in summary["field_consistency"].items():
        lines.append(f"- `{key}`: present `{value['present_count']}`, missing `{value['missing_count']}`")
    lines.extend(["", "## Article Summary", ""])
    for row in results:
        lines.append(
            f"- `{row['index']}`. status `{row['request_status']}` | checkpoint `{row['page_characteristics']['blocked_or_checkpointed']}` | `{row['url']}` | paragraphs `{row['extracted_values']['article_paragraph_count_meaningful']}`"
        )

    (OUTPUT_DIR / "Feed-Article-Audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    xml_text = fetch_text(FEED_URL)
    items = extract_feed_items(xml_text, limit=args.limit)
    results = [audit_article(item) for item in items]
    summary = build_summary(results)
    write_outputs(results, summary)
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
