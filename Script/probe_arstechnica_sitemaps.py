import json
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path


SITEMAP_CANDIDATES = [
    "https://arstechnica.com/news-sitemap.xml",
    "https://arstechnica.com/sitemap.xml",
    "https://arstechnica.com/sitemap_index.xml",
    "https://arstechnica.com/wp-sitemap.xml",
]
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\Ars Technica")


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


def inspect_url(url: str) -> dict:
    try:
        status, final_url, content_type, body = fetch_response(url)
        xml_text = body.decode("utf-8", errors="replace")
        root = ET.fromstring(xml_text)
        children = list(root)
        return {
            "url": url,
            "status": status,
            "final_url": final_url,
            "content_type": content_type,
            "root_tag": root.tag,
            "child_count": len(children),
            "body_preview": xml_text[:300],
        }
    except Exception as exc:
        try:
            status, final_url, content_type, body = fetch_response(url)
            preview = body.decode("utf-8", errors="replace")[:300]
        except Exception:
            status = "error"
            final_url = ""
            content_type = ""
            preview = ""
        return {
            "url": url,
            "status": "error",
            "error": str(exc),
            "final_url": final_url,
            "content_type": content_type,
            "body_preview": preview,
        }


def build_markdown(results: list[dict]) -> str:
    lines = [
        "# Ars Technica - Sitemap Probe",
        "",
        "## Endpoint Kandidat yang Dicek",
        "",
    ]
    for result in results:
        lines.append(f"### `{result['url']}`")
        lines.append("")
        if result.get("status") == "error":
            lines.append("- Status: `error`")
            lines.append(f"- Error: `{result['error']}`")
            if result.get("final_url"):
                lines.append(f"- Final URL: `{result['final_url']}`")
            if result.get("content_type"):
                lines.append(f"- Content-Type: `{result['content_type']}`")
            if result.get("body_preview"):
                preview = result["body_preview"].replace("`", "'")
                lines.append(f"- Body preview: `{preview}`")
        else:
            lines.append(f"- Status HTTP: `{result['status']}`")
            lines.append(f"- Final URL: `{result.get('final_url', '')}`")
            lines.append(f"- Content-Type: `{result.get('content_type', '')}`")
            lines.append(f"- Root tag: `{result.get('root_tag', '')}`")
            lines.append(f"- Child count: `{result.get('child_count', 0)}`")
        lines.append("")
    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results = [inspect_url(url) for url in SITEMAP_CANDIDATES]
    (OUTPUT_DIR / "Sitemap-Probe.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "Sitemap-Probe.md").write_text(
        build_markdown(results),
        encoding="utf-8",
    )
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
