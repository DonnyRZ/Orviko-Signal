import json
import ssl
import urllib.request
from pathlib import Path


ROBOTS_URL = "https://techcrunch.com/robots.txt"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\TechCrunch")


def fetch_text(url: str) -> tuple[int, str, dict, str]:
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
        body = response.read().decode("utf-8", errors="replace")
        return response.status, response.geturl(), dict(response.headers.items()), body


def parse_robots(text: str) -> dict:
    groups = []
    current_group = None
    sitemaps = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip().lower()
        value = value.strip()

        if key == "user-agent":
            current_group = {
                "user_agents": [value],
                "allow": [],
                "disallow": [],
                "crawl_delay": [],
            }
            groups.append(current_group)
        elif key == "sitemap":
            sitemaps.append(value)
        elif current_group is not None:
            if key == "allow":
                current_group["allow"].append(value)
            elif key == "disallow":
                current_group["disallow"].append(value)
            elif key == "crawl-delay":
                current_group["crawl_delay"].append(value)

    wildcard_groups = [group for group in groups if "*" in group["user_agents"]]
    return {
        "group_count": len(groups),
        "wildcard_group_count": len(wildcard_groups),
        "groups": groups,
        "wildcard_groups": wildcard_groups,
        "sitemaps": sitemaps,
    }


def build_markdown(status: int, final_url: str, headers: dict, raw_text: str, parsed: dict) -> str:
    lines = [
        "# TechCrunch - Robots",
        "",
        "## Sumber",
        "",
        f"- `{ROBOTS_URL}`",
        "",
        "## Hasil Pemeriksaan",
        "",
        f"- Status HTTP: `{status}`",
        f"- Final URL: `{final_url}`",
        f"- Content-Type: `{headers.get('Content-Type', '')}`",
        f"- Jumlah grup user-agent yang terlihat: `{parsed['group_count']}`",
        f"- Jumlah sitemap yang diumumkan: `{len(parsed['sitemaps'])}`",
        "",
        "## Aturan untuk `User-agent: *`",
        "",
        f"- Jumlah blok wildcard yang terlihat: `{parsed['wildcard_group_count']}`",
        "",
    ]

    for index, group in enumerate(parsed["wildcard_groups"], start=1):
        lines.append(f"### Blok Wildcard {index}")
        lines.append("")
        if group["allow"]:
            lines.append("Allow:")
            for item in group["allow"]:
                lines.append(f"- `{item}`")
        if group["disallow"]:
            lines.append("Disallow:")
            for item in group["disallow"]:
                lines.append(f"- `{item}`")
        if group["crawl_delay"]:
            lines.append("Crawl-delay:")
            for item in group["crawl_delay"]:
                lines.append(f"- `{item}`")
        if not group["allow"] and not group["disallow"] and not group["crawl_delay"]:
            lines.append("- Tidak ada aturan eksplisit di blok ini.")
        lines.append("")

    lines.extend(["## Sitemap yang Diumumkan", ""])
    if parsed["sitemaps"]:
        for sitemap in parsed["sitemaps"]:
            lines.append(f"- `{sitemap}`")
    else:
        lines.append("- Tidak ada sitemap yang diumumkan di `robots.txt`.")

    lines.extend(
        [
            "",
            "## Preview Response",
            "",
            "```text",
            raw_text[:3000],
            "```",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    status, final_url, headers, raw_text = fetch_text(ROBOTS_URL)
    parsed = parse_robots(raw_text)

    (OUTPUT_DIR / "robots.raw.txt").write_text(raw_text, encoding="utf-8")
    (OUTPUT_DIR / "robots.json").write_text(
        json.dumps(
            {
                "url": ROBOTS_URL,
                "status": status,
                "final_url": final_url,
                "headers": headers,
                "parsed": parsed,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "robots.md").write_text(
        build_markdown(status, final_url, headers, raw_text, parsed),
        encoding="utf-8",
    )
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
