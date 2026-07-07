import gzip
import json
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from urllib.error import HTTPError


SITEMAP_INDEX_URL = "http://www.bleepingcomputer.com/sitemap_index.xml.gz"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\BleepingComputer")
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def fetch_response(url: str) -> tuple[int, str, dict, bytes]:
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
    with urllib.request.urlopen(request, timeout=60, context=context) as response:
        headers = {key: value for key, value in response.headers.items()}
        return response.status, response.geturl(), headers, response.read()


def fetch_response_safe(url: str) -> dict:
    try:
        status, final_url, headers, body = fetch_response(url)
        return {
            "url": url,
            "status": status,
            "final_url": final_url,
            "headers": headers,
            "body": body,
            "error": "",
        }
    except HTTPError as exc:
        body = exc.read()
        headers = {key: value for key, value in exc.headers.items()}
        return {
            "url": url,
            "status": exc.code,
            "final_url": exc.geturl(),
            "headers": headers,
            "body": body,
            "error": str(exc),
        }
    except Exception as exc:
        return {
            "url": url,
            "status": "error",
            "final_url": "",
            "headers": {},
            "body": b"",
            "error": str(exc),
        }


def decode_maybe_gzip(data: bytes) -> str:
    if data[:2] == b"\x1f\x8b":
        return gzip.decompress(data).decode("utf-8", errors="replace")
    return data.decode("utf-8", errors="replace")


def classify_url(url: str) -> str:
    lower = url.lower()
    if "news-sitemap" in lower:
        return "news-sitemap"
    if "post-sitemap" in lower:
        return "post-sitemap"
    if "page-sitemap" in lower:
        return "page-sitemap"
    if "category-sitemap" in lower:
        return "category-sitemap"
    if "post_tag-sitemap" in lower:
        return "tag-sitemap"
    if "author-sitemap" in lower:
        return "author-sitemap"
    return "other"


def summarize_urls(urls: list[str]) -> dict:
    counter = Counter()
    for item in urls:
        parts = [part for part in item.split("/") if part]
        if len(parts) >= 4 and parts[0].startswith("http"):
            group = parts[3]
        elif len(parts) >= 2:
            group = parts[1]
        else:
            group = ""
        counter[group] += 1
    return {
        "entry_count": len(urls),
        "top_path_groups": dict(counter.most_common(10)),
        "first_samples": urls[:5],
        "last_samples": urls[-5:] if len(urls) >= 5 else urls,
    }


def analyze_child_sitemap(url: str) -> dict:
    response = fetch_response_safe(url)
    body_text = decode_maybe_gzip(response["body"]) if response["body"] else ""

    result = {
        "url": url,
        "kind": classify_url(url),
        "status": response["status"],
        "final_url": response["final_url"],
        "content_type": response["headers"].get("Content-Type", ""),
        "server": response["headers"].get("Server", ""),
        "body_length": len(response["body"]),
        "body_preview": body_text[:200],
        "error": response["error"],
    }

    if isinstance(response["status"], int) and 200 <= response["status"] < 300:
        try:
            stripped = body_text.lstrip()
            if stripped.startswith("<?xml") or stripped.startswith("<urlset") or stripped.startswith("<sitemapindex"):
                root = ET.fromstring(body_text)
                urls = [node.text.strip() for node in root.findall("sm:url/sm:loc", NS) if node.text]
                result["root_tag"] = root.tag
                result["format"] = "xml"
                result.update(summarize_urls(urls))
            else:
                urls = [line.strip() for line in body_text.splitlines() if line.strip().startswith("http")]
                result["format"] = "txt-url-list"
                result.update(summarize_urls(urls))
        except Exception as exc:
            result["parse_error"] = str(exc)
    return result


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    root_response = fetch_response_safe(SITEMAP_INDEX_URL)
    root_text = decode_maybe_gzip(root_response["body"]) if root_response["body"] else ""

    data = {
        "url": SITEMAP_INDEX_URL,
        "root_status": root_response["status"],
        "root_final_url": root_response["final_url"],
        "root_content_type": root_response["headers"].get("Content-Type", ""),
        "root_server": root_response["headers"].get("Server", ""),
        "root_body_length": len(root_response["body"]),
        "root_body_preview": root_text[:300],
        "root_error": root_response["error"],
        "root_tag": "",
        "child_sitemaps": [],
    }

    lines = [
        "# BleepingComputer - Sitemap Index",
        "",
        f"- URL: `{SITEMAP_INDEX_URL}`",
        f"- Root status: `{root_response['status']}`",
        f"- Root final URL: `{root_response['final_url']}`",
        f"- Root content type: `{root_response['headers'].get('Content-Type', '')}`",
        f"- Root body length: `{len(root_response['body'])}` byte",
    ]

    if root_response["headers"].get("cf-mitigated"):
        lines.append(f"- `cf-mitigated`: `{root_response['headers'].get('cf-mitigated')}`")
    if root_response["headers"].get("Server"):
        lines.append(f"- `Server`: `{root_response['headers'].get('Server')}`")

    parsed_children = []
    if isinstance(root_response["status"], int) and 200 <= root_response["status"] < 300:
        try:
            root = ET.fromstring(root_text)
            data["root_tag"] = root.tag
            children = []
            for node in root.findall("sm:sitemap", NS):
                loc = (node.findtext("sm:loc", default="", namespaces=NS) or "").strip()
                lastmod = (node.findtext("sm:lastmod", default="", namespaces=NS) or "").strip()
                children.append({"url": loc, "lastmod": lastmod})
            for child in children:
                detail = analyze_child_sitemap(child["url"])
                detail["lastmod"] = child["lastmod"]
                parsed_children.append(detail)
            data["child_sitemaps"] = parsed_children
            lines.append(f"- Root tag: `{root.tag}`")
            lines.append(f"- Total child sitemap: `{len(parsed_children)}`")
        except Exception as exc:
            data["root_parse_error"] = str(exc)
            lines.append(f"- Root parse error: `{exc}`")
    else:
        lines.append("- Root index tidak berhasil diparse sebagai XML pada audit ini.")
        if root_response["error"]:
            lines.append(f"- Error: `{root_response['error']}`")

    lines.extend(["", "## Root Preview", "", "```html", root_text[:500], "```", ""])

    if parsed_children:
        lines.extend(["## Ringkasan Child Sitemap", ""])
        for child in parsed_children:
            lines.append(f"### `{child['url']}`")
            lines.append("")
            lines.append(f"- Kind: `{child['kind']}`")
            lines.append(f"- Status: `{child['status']}`")
            lines.append(f"- Final URL: `{child['final_url']}`")
            lines.append(f"- Content-Type: `{child['content_type']}`")
            lines.append(f"- Body length: `{child['body_length']}` byte")
            if child.get("entry_count") is not None:
                lines.append(f"- Entry count: `{child.get('entry_count', 0)}`")
            if child.get("lastmod"):
                lines.append(f"- Lastmod: `{child['lastmod']}`")
            if child.get("top_path_groups"):
                lines.append("- Top path groups:")
                for key, value in child["top_path_groups"].items():
                    lines.append(f"  - `{key}`: `{value}`")
            if child.get("first_samples"):
                lines.append("- First samples:")
                for sample in child["first_samples"]:
                    lines.append(f"  - `{sample}`")
            if child.get("parse_error"):
                lines.append(f"- Parse error: `{child['parse_error']}`")
            if child.get("error"):
                lines.append(f"- Error: `{child['error']}`")
            lines.append("")

    (OUTPUT_DIR / "Sitemap-Index.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "Sitemap-Index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
