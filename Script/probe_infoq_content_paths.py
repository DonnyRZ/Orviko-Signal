import json
import ssl
import urllib.request
from pathlib import Path
from urllib.error import HTTPError


PATHS = [
    "https://www.infoq.com/news/",
    "https://www.infoq.com/articles/",
    "https://www.infoq.com/podcasts/",
    "https://www.infoq.com/presentations/",
]
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\InfoQ")


def fetch_response(url: str) -> dict:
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
    try:
        with urllib.request.urlopen(request, timeout=30, context=context) as response:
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


def inspect_url(url: str) -> dict:
    response = fetch_response(url)
    text = response["body"].decode("utf-8", errors="replace")
    return {
        "url": url,
        "status": response["status"],
        "final_url": response["final_url"],
        "content_type": response["headers"].get("Content-Type", ""),
        "body_length": len(response["body"]),
        "body_preview": text[:300],
        "error": response["error"],
    }


def build_markdown(results: list[dict]) -> str:
    lines = [
        "# InfoQ - Content Path Probe",
        "",
        "## Jalur Konten yang Dicek",
        "",
    ]
    for result in results:
        lines.append(f"### `{result['url']}`")
        lines.append("")
        lines.append(f"- Status: `{result['status']}`")
        lines.append(f"- Final URL: `{result['final_url']}`")
        lines.append(f"- Content-Type: `{result['content_type']}`")
        lines.append(f"- Body length: `{result['body_length']}` byte")
        if result.get("error"):
            lines.append(f"- Error: `{result['error']}`")
        lines.append("- Preview:")
        lines.append("```text")
        lines.append(result["body_preview"])
        lines.append("```")
        lines.append("")
    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results = [inspect_url(url) for url in PATHS]
    (OUTPUT_DIR / "Content-Path-Probe.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "Content-Path-Probe.md").write_text(
        build_markdown(results),
        encoding="utf-8",
    )
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
