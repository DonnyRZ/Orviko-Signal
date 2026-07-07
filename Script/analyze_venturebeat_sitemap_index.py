import json
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.error import HTTPError


SITEMAP_URL = "https://venturebeat.com/sitemap.xml"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\VentureBeat")
XML_NAMESPACES = {
    "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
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


def local_name(tag: str) -> str:
    if "}" in tag:
        return tag.split("}", 1)[1]
    return tag


def inspect_child_sitemap(url: str) -> dict:
    response = fetch_response(url)
    text = response["body"].decode("utf-8", errors="replace")
    result = {
        "url": url,
        "status": response["status"],
        "final_url": response["final_url"],
        "content_type": response["headers"].get("Content-Type", ""),
        "body_length": len(response["body"]),
        "body_preview": text[:400],
        "error": response["error"],
    }

    if not isinstance(response["status"], int) or not (200 <= response["status"] < 300):
        return result

    try:
        root = ET.fromstring(text)
        root_name = local_name(root.tag)
        result["root_tag"] = root_name
        if root_name == "urlset":
            urls = root.findall("sm:url", XML_NAMESPACES)
            result["url_count"] = len(urls)
            samples = []
            for node in urls[:10]:
                samples.append(
                    {
                        "loc": (node.findtext("sm:loc", default="", namespaces=XML_NAMESPACES) or "").strip(),
                        "lastmod": (node.findtext("sm:lastmod", default="", namespaces=XML_NAMESPACES) or "").strip(),
                    }
                )
            result["sample_urls"] = samples
        elif root_name == "sitemapindex":
            sitemaps = root.findall("sm:sitemap", XML_NAMESPACES)
            result["sitemap_count"] = len(sitemaps)
            samples = []
            for node in sitemaps[:10]:
                samples.append(
                    {
                        "loc": (node.findtext("sm:loc", default="", namespaces=XML_NAMESPACES) or "").strip(),
                        "lastmod": (node.findtext("sm:lastmod", default="", namespaces=XML_NAMESPACES) or "").strip(),
                    }
                )
            result["sample_sitemaps"] = samples
    except Exception as exc:
        result["parse_error"] = str(exc)

    return result


def build_markdown(root_result: dict, child_results: list[dict]) -> str:
    lines = [
        "# VentureBeat - Sitemap Index",
        "",
        "## Sumber",
        "",
        f"- `{SITEMAP_URL}`",
        "",
        "## Root Sitemap",
        "",
        f"- Status: `{root_result['status']}`",
        f"- Final URL: `{root_result['final_url']}`",
        f"- Content-Type: `{root_result['content_type']}`",
        f"- Body length: `{root_result['body_length']}` byte",
        f"- Root tag: `{root_result.get('root_tag', '')}`",
    ]

    if root_result.get("sitemap_count") is not None:
        lines.append(f"- Jumlah child sitemap: `{root_result['sitemap_count']}`")
    if root_result.get("url_count") is not None:
        lines.append(f"- Jumlah URL langsung di root: `{root_result['url_count']}`")
    if root_result.get("error"):
        lines.append(f"- Error: `{root_result['error']}`")
    if root_result.get("parse_error"):
        lines.append(f"- Parse error: `{root_result['parse_error']}`")

    if root_result.get("sample_sitemaps"):
        lines.append("- Contoh child sitemap:")
        for item in root_result["sample_sitemaps"]:
            lines.append(f"  - `{item['lastmod']}` | `{item['loc']}`")

    lines.extend(["", "## Child Sitemap Audit", ""])

    urlset_count = sum(1 for item in child_results if item.get("root_tag") == "urlset")
    nested_index_count = sum(1 for item in child_results if item.get("root_tag") == "sitemapindex")
    failing_count = sum(
        1 for item in child_results if not (isinstance(item["status"], int) and 200 <= item["status"] < 300)
    )

    lines.append(f"- Total child sitemap yang diaudit: `{len(child_results)}`")
    lines.append(f"- Child bertipe `urlset`: `{urlset_count}`")
    lines.append(f"- Child bertipe `sitemapindex`: `{nested_index_count}`")
    lines.append(f"- Child gagal diambil: `{failing_count}`")
    lines.append("")

    for child in child_results:
        lines.append(f"### `{child['url']}`")
        lines.append("")
        lines.append(f"- Status: `{child['status']}`")
        lines.append(f"- Final URL: `{child['final_url']}`")
        lines.append(f"- Content-Type: `{child['content_type']}`")
        lines.append(f"- Body length: `{child['body_length']}` byte")
        if child.get("root_tag"):
            lines.append(f"- Root tag: `{child['root_tag']}`")
        if child.get("url_count") is not None:
            lines.append(f"- Jumlah URL: `{child['url_count']}`")
        if child.get("sitemap_count") is not None:
            lines.append(f"- Jumlah nested sitemap: `{child['sitemap_count']}`")
        if child.get("error"):
            lines.append(f"- Error: `{child['error']}`")
        if child.get("parse_error"):
            lines.append(f"- Parse error: `{child['parse_error']}`")
        if child.get("sample_urls"):
            lines.append("- Contoh URL:")
            for item in child["sample_urls"][:5]:
                lines.append(f"  - `{item['lastmod']}` | `{item['loc']}`")
        if child.get("sample_sitemaps"):
            lines.append("- Contoh nested sitemap:")
            for item in child["sample_sitemaps"][:5]:
                lines.append(f"  - `{item['lastmod']}` | `{item['loc']}`")
        lines.append("- Preview:")
        lines.append("```text")
        lines.append(child["body_preview"])
        lines.append("```")
        lines.append("")

    lines.extend(
        [
            "## Kesimpulan Awal",
            "",
            "- Dokumen ini memetakan struktur nyata dari `sitemap.xml` VentureBeat.",
            "- Jika root sitemap berupa index, semua child sitemap harus dipahami dulu sebelum lanjut ke audit artikel.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    root_response = fetch_response(SITEMAP_URL)
    root_text = root_response["body"].decode("utf-8", errors="replace")
    root_result = {
        "url": SITEMAP_URL,
        "status": root_response["status"],
        "final_url": root_response["final_url"],
        "content_type": root_response["headers"].get("Content-Type", ""),
        "body_length": len(root_response["body"]),
        "body_preview": root_text[:400],
        "error": root_response["error"],
    }

    child_results = []
    child_urls = []

    if isinstance(root_response["status"], int) and 200 <= root_response["status"] < 300:
        try:
            root = ET.fromstring(root_text)
            root_name = local_name(root.tag)
            root_result["root_tag"] = root_name
            if root_name == "sitemapindex":
                sitemaps = root.findall("sm:sitemap", XML_NAMESPACES)
                root_result["sitemap_count"] = len(sitemaps)
                root_result["sample_sitemaps"] = [
                    {
                        "loc": (node.findtext("sm:loc", default="", namespaces=XML_NAMESPACES) or "").strip(),
                        "lastmod": (node.findtext("sm:lastmod", default="", namespaces=XML_NAMESPACES) or "").strip(),
                    }
                    for node in sitemaps[:10]
                ]
                child_urls = [
                    (node.findtext("sm:loc", default="", namespaces=XML_NAMESPACES) or "").strip()
                    for node in sitemaps
                    if (node.findtext("sm:loc", default="", namespaces=XML_NAMESPACES) or "").strip()
                ]
            elif root_name == "urlset":
                urls = root.findall("sm:url", XML_NAMESPACES)
                root_result["url_count"] = len(urls)
                root_result["sample_urls"] = [
                    {
                        "loc": (node.findtext("sm:loc", default="", namespaces=XML_NAMESPACES) or "").strip(),
                        "lastmod": (node.findtext("sm:lastmod", default="", namespaces=XML_NAMESPACES) or "").strip(),
                    }
                    for node in urls[:10]
                ]
        except Exception as exc:
            root_result["parse_error"] = str(exc)

    for child_url in child_urls:
        child_results.append(inspect_child_sitemap(child_url))

    (OUTPUT_DIR / "Sitemap-Index.json").write_text(
        json.dumps({"root": root_result, "children": child_results}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "Sitemap-Index.md").write_text(
        build_markdown(root_result, child_results),
        encoding="utf-8",
    )
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
