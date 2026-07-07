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


NEWS_SITEMAP_URL = "https://techcrunch.com/news-sitemap.xml"
NEWS_NS = {
    "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "news": "http://www.google.com/schemas/sitemap-news/0.9",
}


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


def fetch_text(url: str, timeout: int) -> str:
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
    with urllib.request.urlopen(request, timeout=timeout, context=context) as response:
        return response.read().decode("utf-8", errors="replace")


def extract_news_sitemap_items(xml_text: str, limit: int | None) -> list[dict]:
    root = ET.fromstring(xml_text)
    items = []
    for index, url_node in enumerate(root.findall("sm:url", NEWS_NS), start=1):
        loc = url_node.findtext("sm:loc", default="", namespaces=NEWS_NS).strip()
        title = url_node.findtext(
            "news:news/news:title", default="", namespaces=NEWS_NS
        ).strip()
        publication_date = url_node.findtext(
            "news:news/news:publication_date", default="", namespaces=NEWS_NS
        ).strip()
        language = url_node.findtext(
            "news:news/news:publication/news:language", default="", namespaces=NEWS_NS
        ).strip()
        publication_name = url_node.findtext(
            "news:news/news:publication/news:name", default="", namespaces=NEWS_NS
        ).strip()

        items.append(
            {
                "index": index,
                "title": title,
                "link": loc,
                "publication_date": publication_date,
                "language": language,
                "publication_name": publication_name,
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
    for pattern in (r"<article\b.*?</article>", r"<main\b.*?</main>"):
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
        return value in {"NewsArticle", "Article"}
    if isinstance(value, list):
        return any(
            isinstance(item, str) and item in {"NewsArticle", "Article"}
            for item in value
        )
    return False


def audit_article(sample: dict, timeout: int) -> dict:
    html_text = fetch_text(sample["link"], timeout=timeout)

    parser = HeadParser()
    parser.feed(html_text)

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

    news_article_nodes = [
        node for node in json_ld_nodes if is_article_type(node.get("@type"))
    ]

    published_at_json_ld = ""
    headline_json_ld = ""
    image_json_ld = ""
    for node in news_article_nodes:
        if not published_at_json_ld:
            published_at_json_ld = str(node.get("datePublished", "")).strip()
        if not headline_json_ld:
            headline_json_ld = str(node.get("headline", "")).strip()
        if not image_json_ld:
            image_value = node.get("image", "")
            if isinstance(image_value, str):
                image_json_ld = image_value.strip()
            elif isinstance(image_value, list) and image_value:
                image_json_ld = str(image_value[0]).strip()
            elif isinstance(image_value, dict):
                image_json_ld = str(image_value.get("url", "")).strip()

    return {
        "index": sample["index"],
        "news_title": sample["title"],
        "news_publication_date": sample["publication_date"],
        "url": sample["link"],
        "field_availability": {
            "canonical_url": bool(canonical_url),
            "title_tag": bool(parser.title.strip()),
            "og_title": bool(og_title),
            "twitter_title": bool(twitter_title),
            "meta_description": bool(meta_description),
            "published_at_meta": bool(published_at_meta),
            "json_ld_present": bool(parser.json_ld_blocks),
            "news_article_json_ld": bool(news_article_nodes),
            "og_image": bool(og_image),
            "article_paragraphs_in_initial_html": bool(raw_paragraphs),
        },
        "extracted_values": {
            "canonical_url": canonical_url,
            "title_tag": parser.title.strip(),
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
            "content_in_initial_html": bool(raw_paragraphs),
            "needs_javascript_for_basic_article_text": not bool(meaningful_paragraphs),
            "json_ld_block_count": len(parser.json_ld_blocks),
            "news_article_json_ld_count": len(news_article_nodes),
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

    return {
        "audited_articles": len(results),
        "field_consistency": consistency,
    }


def write_outputs(output_dir: Path, results: list[dict], summary: dict) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    (output_dir / "details.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (output_dir / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    with (output_dir / "summary.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "index",
                "url",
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
        "# TechCrunch News Sitemap Article Audit",
        "",
        f"- Total audited: `{summary['audited_articles']}`",
        "",
        "## Field Consistency",
        "",
    ]
    for key, value in summary["field_consistency"].items():
        lines.append(
            f"- `{key}`: present `{value['present_count']}`, missing `{value['missing_count']}`"
        )

    lines.extend(["", "## Article Summary", ""])
    for row in results:
        lines.append(
            f"- `{row['index']}`. `{row['url']}` | "
            f"paragraphs `{row['extracted_values']['article_paragraph_count_meaningful']}` | "
            f"json-ld `{row['field_availability']['news_article_json_ld']}`"
        )

    (output_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument(
        "--output-dir",
        default="Script/Result/techcrunch-news-sitemap-audit",
    )
    args = parser.parse_args()

    xml_text = fetch_text(NEWS_SITEMAP_URL, timeout=args.timeout)
    items = extract_news_sitemap_items(xml_text, limit=None)
    results = [audit_article(item, timeout=args.timeout) for item in items]
    summary = build_summary(results)
    write_outputs(Path(args.output_dir), results, summary)

    print(f"Saved results to: {Path(args.output_dir).resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
