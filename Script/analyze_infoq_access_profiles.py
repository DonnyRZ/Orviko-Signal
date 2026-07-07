import json
import re
import ssl
import urllib.request
from pathlib import Path
from urllib.error import HTTPError


TARGETS = [
    "https://www.infoq.com/",
    "https://www.infoq.com/robots.txt",
    "https://www.infoq.com/sitemap.xml",
    "https://www.infoq.com/feed/",
    "https://www.infoq.com/news/",
]

PROFILES = [
    {
        "profile_id": "python_default_headers",
        "headers": {
            "User-Agent": "Python-urllib/3.x",
        },
    },
    {
        "profile_id": "browser_like_minimal",
        "headers": {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/138.0.0.0 Safari/537.36"
            ),
            "Accept": (
                "text/html,application/xhtml+xml,application/xml;q=0.9,"
                "image/avif,image/webp,*/*;q=0.8"
            ),
            "Accept-Language": "en-US,en;q=0.9,id;q=0.8",
        },
    },
    {
        "profile_id": "browser_like_navigation",
        "headers": {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/138.0.0.0 Safari/537.36"
            ),
            "Accept": (
                "text/html,application/xhtml+xml,application/xml;q=0.9,"
                "image/avif,image/webp,image/apng,*/*;q=0.8"
            ),
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "identity",
            "Cache-Control": "max-age=0",
            "Upgrade-Insecure-Requests": "1",
            "Sec-Fetch-Site": "none",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-User": "?1",
            "Sec-Fetch-Dest": "document",
        },
    },
]

OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\InfoQ")


def detect_human_verification(text: str) -> bool:
    lowered = text.lower()
    markers = [
        "human verification",
        "let's confirm you are human",
        "complete the security check before continuing",
        "awswafcookiedomainlist",
        "gokuprops",
    ]
    return any(marker in lowered for marker in markers)


def extract_title(text: str) -> str:
    match = re.search(r"<title>(.*?)</title>", text, flags=re.I | re.S)
    if not match:
        return ""
    return " ".join(match.group(1).split())


def fetch(url: str, headers: dict[str, str]) -> dict:
    request = urllib.request.Request(url, headers=headers)
    context = ssl.create_default_context()
    try:
        with urllib.request.urlopen(request, timeout=30, context=context) as response:
            body = response.read()
            return {
                "status": response.status,
                "final_url": response.geturl(),
                "headers": {key: value for key, value in response.headers.items()},
                "body": body,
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


def inspect_target(url: str, profile: dict) -> dict:
    response = fetch(url, profile["headers"])
    text = response["body"].decode("utf-8", errors="replace")
    return {
        "url": url,
        "profile_id": profile["profile_id"],
        "status": response["status"],
        "final_url": response["final_url"],
        "content_type": response["headers"].get("Content-Type", ""),
        "server": response["headers"].get("Server", ""),
        "body_length": len(response["body"]),
        "title": extract_title(text),
        "human_verification_detected": detect_human_verification(text),
        "body_preview": text[:400],
        "error": response["error"],
    }


def build_markdown(results: list[dict]) -> str:
    lines = [
        "# InfoQ - Access Profile Audit",
        "",
        "## Tujuan",
        "",
        "- menguji apakah beberapa profil request yang masih wajar untuk crawler Python bisa mengakses endpoint utama InfoQ",
        "- membedakan antara blokir pada satu endpoint tertentu vs blokir yang konsisten lintas endpoint",
        "",
        "## Endpoint yang Diuji",
        "",
    ]
    for url in TARGETS:
        lines.append(f"- `{url}`")

    lines.extend(["", "## Profil Request yang Diuji", ""])
    for profile in PROFILES:
        lines.append(f"- `{profile['profile_id']}`")

    lines.extend(["", "## Hasil", ""])
    for result in results:
        lines.append(f"### `{result['profile_id']}` -> `{result['url']}`")
        lines.append("")
        lines.append(f"- Status: `{result['status']}`")
        lines.append(f"- Final URL: `{result['final_url']}`")
        lines.append(f"- Content-Type: `{result['content_type']}`")
        lines.append(f"- Server: `{result['server']}`")
        lines.append(f"- Body length: `{result['body_length']}` byte")
        lines.append(f"- Title: `{result['title']}`")
        lines.append(f"- Human verification detected: `{result['human_verification_detected']}`")
        if result["error"]:
            lines.append(f"- Error: `{result['error']}`")
        lines.append("- Preview:")
        lines.append("```text")
        lines.append(result["body_preview"])
        lines.append("```")
        lines.append("")

    blocked_count = sum(1 for result in results if result["human_verification_detected"])
    total_count = len(results)
    lines.extend(
        [
            "## Kesimpulan",
            "",
            f"- `{blocked_count}` dari `{total_count}` kombinasi request menampilkan pola human verification.",
            "- Jika beberapa profil request browser-like tetap mendapat halaman verifikasi yang sama, berarti masalahnya bukan sekadar user-agent kosong.",
            "- Dalam audit ini, endpoint utama InfoQ belum bisa dianggap stable untuk automation Python biasa.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results = []
    for profile in PROFILES:
        for url in TARGETS:
            results.append(inspect_target(url, profile))

    (OUTPUT_DIR / "Access-Profile.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "Access-Profile.md").write_text(
        build_markdown(results),
        encoding="utf-8",
    )
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
