import json
import ssl
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path


SITEMAP_INDEX_URL = "https://www.theverge.com/sitemaps"
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\The Verge")
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def fetch_text(url: str) -> str:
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
        return response.read().decode("utf-8", errors="replace")


def first_path_group(url: str) -> str:
    path = urllib.parse.urlparse(url).path.strip("/")
    if not path:
        return "[homepage]"
    return path.split("/")[0]


def inspect_urlset(root: ET.Element) -> dict:
    items = []
    groups = Counter()
    for url_node in root.findall("sm:url", NS):
        loc = (url_node.findtext("sm:loc", default="", namespaces=NS) or "").strip()
        if not loc:
            continue
        items.append(loc)
        groups[first_path_group(loc)] += 1
    return {
        "entry_count": len(items),
        "top_path_groups": dict(groups.most_common(10)),
        "first_samples": items[:5],
        "last_samples": items[-5:],
    }


def inspect_child_sitemap(url: str) -> dict:
    try:
        xml_text = fetch_text(url)
        root = ET.fromstring(xml_text)
    except Exception as exc:
        return {
            "url": url,
            "status": "error",
            "error": f"{type(exc).__name__}: {exc}",
        }

    root_tag = root.tag
    if root_tag.endswith("urlset"):
        info = inspect_urlset(root)
        return {
            "url": url,
            "status": "ok",
            "root_tag": root_tag,
            **info,
        }

    if root_tag.endswith("sitemapindex"):
        sitemap_nodes = root.findall("sm:sitemap", NS)
        child_urls = [
            (node.findtext("sm:loc", default="", namespaces=NS) or "").strip()
            for node in sitemap_nodes
        ]
        child_urls = [item for item in child_urls if item]
        return {
            "url": url,
            "status": "ok",
            "root_tag": root_tag,
            "entry_count": len(child_urls),
            "first_samples": child_urls[:5],
            "last_samples": child_urls[-5:],
        }

    return {
        "url": url,
        "status": "ok",
        "root_tag": root_tag,
        "entry_count": 0,
        "first_samples": [],
        "last_samples": [],
    }


def inspect_sitemap_index() -> dict:
    xml_text = fetch_text(SITEMAP_INDEX_URL)
    root = ET.fromstring(xml_text)
    root_tag = root.tag

    if not root_tag.endswith("sitemapindex"):
        return {
            "url": SITEMAP_INDEX_URL,
            "root_tag": root_tag,
            "child_sitemaps": [],
        }

    children = []
    for sitemap_node in root.findall("sm:sitemap", NS):
        loc = (sitemap_node.findtext("sm:loc", default="", namespaces=NS) or "").strip()
        lastmod = (
            sitemap_node.findtext("sm:lastmod", default="", namespaces=NS) or ""
        ).strip()
        if not loc:
            continue
        child_info = inspect_child_sitemap(loc)
        child_info["lastmod"] = lastmod
        children.append(child_info)

    return {
        "url": SITEMAP_INDEX_URL,
        "root_tag": root_tag,
        "child_sitemaps": children,
    }


def build_markdown(data: dict) -> str:
    lines = [
        "# The Verge - Sitemap Index",
        "",
        "## Sumber",
        "",
        f"- `{data['url']}`",
        "",
        "## Hasil Pemeriksaan Root",
        "",
        f"- Root tag: `{data['root_tag']}`",
        f"- Jumlah sitemap turunan yang terlihat: `{len(data['child_sitemaps'])}`",
        "",
        "## Ringkasan Sitemap Turunan",
        "",
    ]

    if data["child_sitemaps"]:
        for child in data["child_sitemaps"]:
            status = child.get("status", "")
            entry_count = child.get("entry_count", 0)
            lines.append(
                f"- `{child['url']}` | status `{status}` | root `{child.get('root_tag', '')}` | entries `{entry_count}`"
            )
    else:
        lines.append("- Tidak ada sitemap turunan yang bisa dicatat.")

    lines.extend(
        [
            "",
            "## Detail Sitemap Turunan",
            "",
        ]
    )

    for child in data["child_sitemaps"]:
        lines.append(f"### `{child['url']}`")
        lines.append("")
        lines.append(f"- Status: `{child.get('status', '')}`")
        if child.get("lastmod"):
            lines.append(f"- Lastmod: `{child['lastmod']}`")
        if child.get("root_tag"):
            lines.append(f"- Root tag: `{child['root_tag']}`")
        lines.append(f"- Entry count: `{child.get('entry_count', 0)}`")
        if child.get("top_path_groups"):
            lines.append("- Top path groups:")
            for key, value in child["top_path_groups"].items():
                lines.append(f"  - `{key}`: `{value}`")
        if child.get("first_samples"):
            lines.append("- First samples:")
            for item in child["first_samples"]:
                lines.append(f"  - `{item}`")
        if child.get("last_samples"):
            lines.append("- Last samples:")
            for item in child["last_samples"]:
                lines.append(f"  - `{item}`")
        if child.get("error"):
            lines.append(f"- Error: `{child['error']}`")
        lines.append("")

    lines.extend(
        [
            "## Kesimpulan Awal",
            "",
            "- Dokumen ini menganalisa sitemap indeks The Verge beserta sitemap turunannya yang terlihat dari root index.",
            "- Evaluasi final apakah sitemap indeks layak dijadikan discovery utama atau sekunder akan diputuskan setelah pola child sitemap ini dibandingkan dengan feed dan news sitemap.",
        ]
    )

    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = inspect_sitemap_index()
    (OUTPUT_DIR / "Sitemap-Index.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "Sitemap-Index.md").write_text(
        build_markdown(data),
        encoding="utf-8",
    )
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
