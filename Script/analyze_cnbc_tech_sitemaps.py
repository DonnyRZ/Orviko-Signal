import json
import ssl
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.error import HTTPError


TECH_SITEMAPS = [
    "https://www.cnbcindonesia.com/tech/sitemap_news.xml",
    "https://www.cnbcindonesia.com/tech/sitemap_image.xml",
    "https://www.cnbcindonesia.com/tech/sitemap_video.xml",
    "https://www.cnbcindonesia.com/tech/sitemap_web.xml",
]
OUTPUT_DIR = Path(r"C:\Project\ORVIKO Signal\Docs\Findings\CNBC Indonesia Tech")
XML_NAMESPACES = {
    "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "news": "http://www.google.com/schemas/sitemap-news/0.9",
    "image": "http://www.google.com/schemas/sitemap-image/1.1",
    "video": "http://www.google.com/schemas/sitemap-video/1.1",
}


def fetch_response(url: str) -> dict:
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
    try:
        with urllib.request.urlopen(request, timeout=60, context=context) as response:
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


def inspect_sitemap(url: str) -> dict:
    response = fetch_response(url)
    text = response["body"].decode("utf-8", errors="replace")
    result = {
        "url": url,
        "status": response["status"],
        "final_url": response["final_url"],
        "content_type": response["headers"].get("Content-Type", ""),
        "body_length": len(response["body"]),
        "body_preview": text[:500],
        "error": response["error"],
    }
    if not isinstance(response["status"], int) or not (200 <= response["status"] < 300):
        return result

    try:
        root = ET.fromstring(text)
        urls = root.findall("sm:url", XML_NAMESPACES)
        result["url_count"] = len(urls)
        samples = []
        feature_counts = {
            "news_block": 0,
            "image_block": 0,
            "video_block": 0,
        }
        for node in urls[:10]:
            loc = (node.findtext("sm:loc", default="", namespaces=XML_NAMESPACES) or "").strip()
            news_block = node.find("news:news", XML_NAMESPACES)
            image_block = node.find("image:image", XML_NAMESPACES)
            video_block = node.find("video:video", XML_NAMESPACES)

            sample = {
                "loc": loc,
                "news_present": news_block is not None,
                "image_present": image_block is not None,
                "video_present": video_block is not None,
                "news_publication_name": "",
                "news_publication_date": "",
                "news_title": "",
                "image_loc": "",
                "video_title": "",
                "video_description": "",
            }

            if news_block is not None:
                feature_counts["news_block"] += 1
                sample["news_publication_name"] = (
                    news_block.findtext("news:publication/news:name", default="", namespaces=XML_NAMESPACES) or ""
                ).strip()
                sample["news_publication_date"] = (
                    news_block.findtext("news:publication_date", default="", namespaces=XML_NAMESPACES) or ""
                ).strip()
                sample["news_title"] = (
                    news_block.findtext("news:title", default="", namespaces=XML_NAMESPACES) or ""
                ).strip()
            if image_block is not None:
                feature_counts["image_block"] += 1
                sample["image_loc"] = (
                    image_block.findtext("image:loc", default="", namespaces=XML_NAMESPACES) or ""
                ).strip()
            if video_block is not None:
                feature_counts["video_block"] += 1
                sample["video_title"] = (
                    video_block.findtext("video:title", default="", namespaces=XML_NAMESPACES) or ""
                ).strip()
                sample["video_description"] = (
                    video_block.findtext("video:description", default="", namespaces=XML_NAMESPACES) or ""
                ).strip()

            samples.append(sample)

        for node in urls[10:]:
            if node.find("news:news", XML_NAMESPACES) is not None:
                feature_counts["news_block"] += 1
            if node.find("image:image", XML_NAMESPACES) is not None:
                feature_counts["image_block"] += 1
            if node.find("video:video", XML_NAMESPACES) is not None:
                feature_counts["video_block"] += 1

        result["feature_counts"] = feature_counts
        result["samples"] = samples
    except Exception as exc:
        result["parse_error"] = str(exc)
    return result


def build_markdown(results: list[dict]) -> str:
    lines = [
        "# CNBC Indonesia Tech - Tech Sitemaps",
        "",
        "## Sumber",
        "",
    ]
    for url in TECH_SITEMAPS:
        lines.append(f"- `{url}`")

    lines.extend(["", "## Hasil Audit", ""])
    for result in results:
        lines.append(f"### `{result['url']}`")
        lines.append("")
        lines.append(f"- Status: `{result['status']}`")
        lines.append(f"- Final URL: `{result['final_url']}`")
        lines.append(f"- Content-Type: `{result['content_type']}`")
        lines.append(f"- Body length: `{result['body_length']}` byte")
        if result.get("url_count") is not None:
            lines.append(f"- Jumlah URL: `{result['url_count']}`")
        if result.get("feature_counts"):
            lines.append(
                f"- `news:news` present: `{result['feature_counts']['news_block']}`"
            )
            lines.append(
                f"- `image:image` present: `{result['feature_counts']['image_block']}`"
            )
            lines.append(
                f"- `video:video` present: `{result['feature_counts']['video_block']}`"
            )
        if result.get("parse_error"):
            lines.append(f"- Parse error: `{result['parse_error']}`")
        if result.get("error"):
            lines.append(f"- Error: `{result['error']}`")
        if result.get("samples"):
            lines.append("- Sampel:")
            for sample in result["samples"][:5]:
                lines.append(
                    f"  - `{sample['loc']}` | news=`{sample['news_present']}` | image=`{sample['image_present']}` | video=`{sample['video_present']}` | news_title=`{sample['news_title']}` | video_title=`{sample['video_title']}`"
                )
        lines.append("- Preview:")
        lines.append("```text")
        lines.append(result["body_preview"])
        lines.append("```")
        lines.append("")

    lines.extend(
        [
            "## Kesimpulan Awal",
            "",
            "- Dokumen ini membedakan struktur field antara sitemap Tech berbasis `news`, `image`, `video`, dan `web`.",
            "- Hasil ini penting untuk menentukan sumber mana yang paling kaya field dan paling tepat untuk discovery artikel Tech.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results = [inspect_sitemap(url) for url in TECH_SITEMAPS]
    (OUTPUT_DIR / "Tech-Sitemaps.json").write_text(
        json.dumps(results, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    (OUTPUT_DIR / "Tech-Sitemaps.md").write_text(
        build_markdown(results),
        encoding="utf-8",
    )
    print(f"Saved results to: {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
