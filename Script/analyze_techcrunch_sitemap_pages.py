import argparse
import csv
import json
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path


SITEMAP_URL_TEMPLATE = "https://techcrunch.com/sitemap-page-{page}.xml"
SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def fetch_xml(url: str, timeout: int) -> str:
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


def first_path_group(loc: str) -> str:
    try:
        path = urllib.parse.urlparse(loc).path.strip("/")
    except Exception:
        return "[invalid-url]"

    if not path:
        return "[homepage]"

    return path.split("/")[0] or "[homepage]"


def analyze_page(page: int, timeout: int) -> dict:
    url = SITEMAP_URL_TEMPLATE.format(page=page)
    xml_text = fetch_xml(url, timeout=timeout)
    root = ET.fromstring(xml_text)
    urls = root.findall("sm:url", SITEMAP_NS)

    groups = Counter()
    samples_first = []
    samples_last = []

    all_locs = []
    for url_node in urls:
        loc_node = url_node.find("sm:loc", SITEMAP_NS)
        if loc_node is None or not loc_node.text:
            continue
        loc = loc_node.text.strip()
        all_locs.append(loc)
        groups[first_path_group(loc)] += 1

    samples_first = all_locs[:5]
    samples_last = all_locs[-5:]

    return {
        "page": page,
        "status": "OK",
        "total_entries": len(all_locs),
        "groups": dict(groups.most_common()),
        "first_samples": samples_first,
        "last_samples": samples_last,
    }


def analyze_range(
    start: int,
    end: int,
    timeout: int,
    delay: float,
    progress_every: int,
) -> list[dict]:
    results = []
    for page in range(start, end + 1):
        if progress_every > 0 and (page == start or (page - start) % progress_every == 0):
            print(f"Checking page {page}...", flush=True)
        try:
            result = analyze_page(page, timeout=timeout)
        except urllib.error.HTTPError as exc:
            result = {
                "page": page,
                "status": f"HTTP {exc.code}",
                "total_entries": 0,
                "groups": {},
                "first_samples": [],
                "last_samples": [],
            }
        except Exception as exc:
            result = {
                "page": page,
                "status": f"ERROR: {type(exc).__name__}",
                "total_entries": 0,
                "groups": {},
                "first_samples": [],
                "last_samples": [],
                "error_message": str(exc),
            }

        results.append(result)
        if delay > 0:
            time.sleep(delay)

    return results


def build_summary(results: list[dict], start: int, end: int) -> dict:
    ok_results = [row for row in results if row["status"] == "OK"]
    non_ok_results = [row for row in results if row["status"] != "OK"]

    pattern_counter = Counter()
    for row in ok_results:
        pattern = ", ".join(
            f"{group}:{count}" for group, count in row["groups"].items()
        )
        pattern_counter[pattern] += 1

    return {
        "range": {"start": start, "end": end},
        "checked_pages": len(results),
        "ok_pages": len(ok_results),
        "non_ok_pages": len(non_ok_results),
        "first_ok_page": ok_results[0]["page"] if ok_results else None,
        "last_ok_page": ok_results[-1]["page"] if ok_results else None,
        "top_group_patterns": [
            {"pattern": pattern, "pages": count}
            for pattern, count in pattern_counter.most_common()
        ],
        "sample_non_ok_pages": non_ok_results[:20],
    }


def write_json(path: Path, payload: dict | list) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def write_csv(path: Path, results: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["page", "status", "total_entries", "groups"])
        for row in results:
            groups_text = ", ".join(
                f"{group}:{count}" for group, count in row["groups"].items()
            )
            writer.writerow(
                [row["page"], row["status"], row["total_entries"], groups_text]
            )


def write_markdown(path: Path, summary: dict, results: list[dict]) -> None:
    lines = [
        "# TechCrunch Sitemap Page Audit",
        "",
        f"- Range: {summary['range']['start']} - {summary['range']['end']}",
        f"- Checked pages: {summary['checked_pages']}",
        f"- OK pages: {summary['ok_pages']}",
        f"- Non-OK pages: {summary['non_ok_pages']}",
        f"- First OK page: {summary['first_ok_page']}",
        f"- Last OK page: {summary['last_ok_page']}",
        "",
        "## Top Group Patterns",
        "",
    ]

    if summary["top_group_patterns"]:
        for item in summary["top_group_patterns"][:20]:
            lines.append(f"- `{item['pattern']}` -> {item['pages']} pages")
    else:
        lines.append("- Tidak ada page yang berhasil dibaca.")

    lines.extend(["", "## Sample Results", ""])
    for row in results[:10]:
        group_text = ", ".join(
            f"{group}:{count}" for group, count in row["groups"].items()
        )
        lines.append(
            f"- Page {row['page']}: status={row['status']}, "
            f"total={row['total_entries']}, groups={group_text}"
        )

    if summary["sample_non_ok_pages"]:
        lines.extend(["", "## Sample Non-OK Pages", ""])
        for row in summary["sample_non_ok_pages"]:
            lines.append(f"- Page {row['page']}: {row['status']}")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Audit TechCrunch sitemap-page-N.xml files."
    )
    parser.add_argument("--start", type=int, default=31)
    parser.add_argument("--end", type=int, default=2055)
    parser.add_argument("--timeout", type=int, default=20)
    parser.add_argument("--delay", type=float, default=0.0)
    parser.add_argument("--progress-every", type=int, default=25)
    parser.add_argument(
        "--output-dir",
        default="Script/Result/techcrunch-sitemap-audit",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.start > args.end:
        print("Error: --start must be <= --end", file=sys.stderr)
        return 1

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    results = analyze_range(
        start=args.start,
        end=args.end,
        timeout=args.timeout,
        delay=args.delay,
        progress_every=args.progress_every,
    )
    summary = build_summary(results, start=args.start, end=args.end)

    write_json(output_dir / "summary.json", summary)
    write_json(output_dir / "details.json", results)
    write_csv(output_dir / "details.csv", results)
    write_markdown(output_dir / "summary.md", summary, results)

    print(f"Saved results to: {output_dir.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
