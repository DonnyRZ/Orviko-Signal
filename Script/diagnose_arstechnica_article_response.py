import json
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path


FEED_URL = "https://arstechnica.com/feed/"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\Ars Technica")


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
    with urllib.request.urlopen(request, timeout=30, context=context) as response:
        headers = {key: value for key, value in response.headers.items()}
        return response.status, response.geturl(), headers, response.read()


def get_first_feed_article() -> str:
    _, _, _, body = fetch_response(FEED_URL)
    root = ET.fromstring(body.decode("utf-8", errors="replace"))
    item = root.find("./channel/item")
    if item is None:
        return ""
    return (item.findtext("link", default="") or "").strip()


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    article_url = get_first_feed_article()
    status, final_url, headers, body = fetch_response(article_url)
    text = body.decode("utf-8", errors="replace")
    data = {
        "article_url": article_url,
        "status": status,
        "final_url": final_url,
        "content_length_bytes": len(body),
        "headers": headers,
        "body_preview": text[:1000],
    }
    (OUTPUT_DIR / "Article-Response-Diagnosis.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    lines = [
        "# Ars Technica - Article Response Diagnosis",
        "",
        f"- Article URL: `{article_url}`",
        f"- Status HTTP: `{status}`",
        f"- Final URL: `{final_url}`",
        f"- Content length: `{len(body)}` bytes",
        f"- Content-Type: `{headers.get('Content-Type', '')}`",
        "",
        "## Header Ringkas",
        "",
    ]
    for key in ["Server", "Content-Type", "Cache-Control", "Set-Cookie", "Location"]:
        if key in headers:
            lines.append(f"- `{key}`: `{headers[key]}`")
    lines.extend(["", "## Body Preview", "", "```html", text[:1000], "```", ""])
    (OUTPUT_DIR / "Article-Response-Diagnosis.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
