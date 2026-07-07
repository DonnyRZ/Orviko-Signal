import json
import ssl
import urllib.request
import argparse
from pathlib import Path
from urllib.error import HTTPError


ROBOTS_URL = "https://www.infoq.com/robots.txt"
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


def parse_robots(text: str) -> dict:
    lines = [line.strip() for line in text.splitlines()]
    sitemaps = []
    groups = []
    current_group = None
    last_directive_was_user_agent = False

    for line in lines:
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip().lower()
        value = value.strip()

        if key == "sitemap":
            sitemaps.append(value)
            continue

        if key == "user-agent":
            if current_group is not None and last_directive_was_user_agent:
                current_group["user_agents"].append(value)
            else:
                current_group = {
                    "user_agents": [value],
                    "allow": [],
                    "disallow": [],
                    "other": [],
                }
                groups.append(current_group)
            last_directive_was_user_agent = True
            continue

        if current_group is None:
            continue

        last_directive_was_user_agent = False
        if key == "allow":
            current_group["allow"].append(value)
        elif key == "disallow":
            current_group["disallow"].append(value)
        else:
            current_group["other"].append({"key": key, "value": value})

    wildcard_groups = [group for group in groups if "*" in group["user_agents"]]

    return {
        "url": ROBOTS_URL,
        "sitemaps": sitemaps,
        "groups": groups,
        "wildcard_groups": wildcard_groups,
        "line_count": len(lines),
    }


def build_markdown(data: dict) -> str:
    lines = [
        "# InfoQ - Robots",
        "",
        "## Sumber",
        "",
        f"- `{data['url']}`",
        "",
        "## Hasil Pemeriksaan",
        "",
        f"- Mode sumber: `{data['source_mode']}`",
        f"- Status HTTP: `{data['status']}`",
        f"- Final URL: `{data['final_url']}`",
        f"- Content-Type: `{data['content_type']}`",
        f"- Jumlah grup user-agent yang terlihat: `{len(data['groups'])}`",
        f"- Jumlah sitemap yang diumumkan: `{len(data['sitemaps'])}`",
        "",
        "## Aturan untuk `User-agent: *`",
        "",
        f"- Jumlah blok wildcard yang terlihat: `{len(data['wildcard_groups'])}`",
        "",
    ]

    if data["wildcard_groups"]:
        for idx, wildcard in enumerate(data["wildcard_groups"], start=1):
            lines.append(f"### Blok Wildcard {idx}")
            lines.append("")
            if wildcard["allow"]:
                lines.append("Allow:")
                for item in wildcard["allow"]:
                    lines.append(f"- `{item}`")
            if wildcard["disallow"]:
                lines.append("Disallow:")
                for item in wildcard["disallow"]:
                    lines.append(f"- `{item}`")
            if wildcard["other"]:
                lines.append("Aturan lain:")
                for item in wildcard["other"]:
                    lines.append(f"- `{item['key']}: {item['value']}`")
            lines.append("")
    else:
        lines.append("- Tidak ditemukan blok wildcard.")
        lines.append("")

    lines.extend(["## Sitemap yang Diumumkan", ""])
    if data["sitemaps"]:
        for sitemap in data["sitemaps"]:
            lines.append(f"- `{sitemap}`")
    else:
        lines.append("- Tidak ditemukan deklarasi sitemap di `robots.txt`.")

    lines.extend(
        [
            "",
            "## Preview Response",
            "",
            "```text",
            data["body_preview"],
            "```",
            "",
            "## Kesimpulan Awal",
            "",
            "- Dokumen ini baru mencatat aturan `robots.txt` sebagai dasar discovery.",
            "- Jika mode sumber adalah `manual`, berarti isi robots berasal dari verifikasi manual pengguna lalu diparse ulang oleh script.",
            "- Keputusan final tentang jalur discovery InfoQ akan ditentukan setelah feed dan sitemap selesai diperiksa.",
            "",
            "## Catatan Raw",
            "",
            "- Raw `robots.txt` disimpan terpisah untuk referensi audit.",
        ]
    )

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-file", type=str, default="")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if args.input_file:
        raw_text = Path(args.input_file).read_text(encoding="utf-8")
        response = {
            "status": "manual",
            "final_url": ROBOTS_URL,
            "headers": {"Content-Type": "text/plain; charset=UTF-8"},
            "body": raw_text.encode("utf-8"),
            "error": "",
        }
        source_mode = "manual"
    else:
        response = fetch_response(ROBOTS_URL)
        raw_text = response["body"].decode("utf-8", errors="replace")
        source_mode = "live-http"

    data = parse_robots(raw_text)
    data["status"] = response["status"]
    data["final_url"] = response["final_url"]
    data["content_type"] = response["headers"].get("Content-Type", "")
    data["body_preview"] = raw_text[:500]
    data["error"] = response["error"]
    data["source_mode"] = source_mode

    (OUTPUT_DIR / "robots.raw.txt").write_text(raw_text, encoding="utf-8")
    (OUTPUT_DIR / "robots.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "robots.md").write_text(
        build_markdown(data),
        encoding="utf-8",
    )

    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
