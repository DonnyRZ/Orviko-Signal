import csv
import json
import shutil
from collections import Counter
from pathlib import Path


ROOT = Path(r"C:\Project\ORVIKO Signal")
RESULT_ROOT = ROOT / "Script" / "Result"
FINDINGS_DIR = ROOT / "Docs" / "Findings" / "TechCrunch"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def copy_article_audit(result_dir_name: str, output_prefix: str) -> None:
    source_dir = RESULT_ROOT / result_dir_name
    shutil.copy2(source_dir / "details.json", FINDINGS_DIR / f"{output_prefix}.json")
    shutil.copy2(source_dir / "summary.csv", FINDINGS_DIR / f"{output_prefix}.csv")
    shutil.copy2(source_dir / "summary.md", FINDINGS_DIR / f"{output_prefix}.md")


def build_news_sitemap_from_article_audit() -> None:
    details = load_json(RESULT_ROOT / "techcrunch-news-sitemap-audit" / "details.json")
    sample_items = []
    for row in details[:10]:
        sample_items.append(
            {
                "index": row.get("index"),
                "title": row.get("news_title", ""),
                "link": row.get("url", ""),
                "publication_date": row.get("news_publication_date", ""),
            }
        )

    payload = {
        "url": "https://techcrunch.com/news-sitemap.xml",
        "sample_item_count": len(sample_items),
        "sample_items": sample_items,
    }
    (FINDINGS_DIR / "News-Sitemap.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    lines = [
        "# TechCrunch - News Sitemap",
        "",
        "## Sumber",
        "",
        "- `https://techcrunch.com/news-sitemap.xml`",
        "",
        "## Sampel Item yang Tercermin dari Audit Artikel",
        "",
        f"- Jumlah item sampel yang tersimpan: `{len(sample_items)}`",
        "",
    ]
    for item in sample_items:
        lines.append(
            f"- `{item['publication_date']}` | `{item['title']}` | `{item['link']}`"
        )
    (FINDINGS_DIR / "News-Sitemap.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def materialize_sitemap_index() -> None:
    batch_dirs = []
    for item in (RESULT_ROOT / "techcrunch-sitemap-audit").iterdir():
        if item.is_dir() and (item / "summary.json").exists() and (item / "details.json").exists():
            batch_dirs.append(item)

    def sort_key(path: Path) -> tuple[int, int]:
        left, right = path.name.split("-", 1)
        return int(left), int(right)

    batch_dirs.sort(key=sort_key)

    batch_summaries = []
    all_details = []
    pattern_counter = Counter()
    for batch_dir in batch_dirs:
        summary = load_json(batch_dir / "summary.json")
        details = load_json(batch_dir / "details.json")
        batch_summaries.append(summary)
        all_details.extend(details)
        for row in details:
            if row.get("status") != "OK":
                continue
            group_text = ", ".join(f"{group}:{count}" for group, count in row.get("groups", {}).items())
            pattern_counter[group_text] += 1

    deduped_by_page = {}
    for row in sorted(all_details, key=lambda item: int(item.get("page", 0))):
        page = int(row.get("page", 0))
        deduped_by_page[page] = row
    deduped_details = [deduped_by_page[page] for page in sorted(deduped_by_page)]

    aggregate = {
        "batches": [
            {
                "name": batch_dir.name,
                "range": summary["range"],
                "checked_pages": summary["checked_pages"],
                "ok_pages": summary["ok_pages"],
                "non_ok_pages": summary["non_ok_pages"],
            }
            for batch_dir, summary in zip(batch_dirs, batch_summaries)
        ],
        "checked_pages": len(deduped_details),
        "ok_pages": sum(1 for row in deduped_details if row.get("status") == "OK"),
        "non_ok_pages": sum(1 for row in deduped_details if row.get("status") != "OK"),
        "first_ok_page": next((row.get("page") for row in deduped_details if row.get("status") == "OK"), None),
        "last_ok_page": next((row.get("page") for row in reversed(deduped_details) if row.get("status") == "OK"), None),
        "top_group_patterns": [
            {"pattern": pattern, "pages": count}
            for pattern, count in pattern_counter.most_common(30)
        ],
        "details": deduped_details,
    }

    (FINDINGS_DIR / "Sitemap-Index.json").write_text(
        json.dumps(aggregate, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    with (FINDINGS_DIR / "Sitemap-Index.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["page", "status", "total_entries", "groups"])
        for row in deduped_details:
            writer.writerow(
                [
                    row.get("page"),
                    row.get("status"),
                    row.get("total_entries"),
                    ", ".join(f"{group}:{count}" for group, count in row.get("groups", {}).items()),
                ]
            )

    lines = [
        "# TechCrunch - Sitemap Index",
        "",
        "## Sumber",
        "",
        "- Root sitemap: `https://techcrunch.com/sitemap.xml`",
        "- Batch audit turunan: `sitemap-page-30.xml` sampai `sitemap-page-2055.xml`",
        "",
        "## Ringkasan Aggregate",
        "",
        f"- Total page sitemap yang diaudit: `{aggregate['checked_pages']}`",
        f"- Page dengan status OK: `{aggregate['ok_pages']}`",
        f"- Page non-OK: `{aggregate['non_ok_pages']}`",
        f"- First OK page: `{aggregate['first_ok_page']}`",
        f"- Last OK page: `{aggregate['last_ok_page']}`",
        "",
        "## Top Group Patterns",
        "",
    ]
    for item in aggregate["top_group_patterns"][:20]:
        lines.append(f"- `{item['pattern']}` -> `{item['pages']}` page")

    lines.extend(["", "## Batch yang Digabung", ""])
    for batch in aggregate["batches"]:
        lines.append(
            f"- `{batch['name']}` | checked `{batch['checked_pages']}` | ok `{batch['ok_pages']}` | non-ok `{batch['non_ok_pages']}`"
        )

    lines.extend(["", "## Sampel Detail", ""])
    for row in deduped_details[:15]:
        lines.append(
            f"- page `{row.get('page')}` | status `{row.get('status')}` | total `{row.get('total_entries')}` | groups `{', '.join(f'{group}:{count}' for group, count in row.get('groups', {}).items())}`"
        )

    (FINDINGS_DIR / "Sitemap-Index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    FINDINGS_DIR.mkdir(parents=True, exist_ok=True)
    copy_article_audit("techcrunch-rss-articles-1-20-audit", "Feed-Article-Audit")
    copy_article_audit("techcrunch-news-sitemap-audit", "News-Sitemap-Article-Audit")
    build_news_sitemap_from_article_audit()
    materialize_sitemap_index()
    print(f"Saved results to: {FINDINGS_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
