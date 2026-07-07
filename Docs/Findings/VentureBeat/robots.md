# VentureBeat - Robots

## Sumber

- `https://venturebeat.com/robots.txt`

## Hasil Pemeriksaan

- Status HTTP: `200`
- Final URL: `https://venturebeat.com/robots.txt`
- Content-Type: `text/plain; charset=utf-8`
- Jumlah grup user-agent yang terlihat: `30`
- Jumlah sitemap yang diumumkan: `2`

## Aturan untuk `User-agent: *`

- Jumlah blok wildcard yang terlihat: `1`

### Blok Wildcard 1

Disallow:
- `/search`
- `/_next/`
- `/api/`
- `/login`
- `/sponsored-posts`

## Sitemap yang Diumumkan

- `https://venturebeat.com/sitemap.xml`
- `https://venturebeat.com/news-sitemap.xml`

## Preview Response

```text
# ============================================================
# Last updated: 2026-03
# ============================================================

# ── Sitemaps ────────────────────────────────────────────────
Sitemap: https://venturebeat.com/sitemap.xml
Sitemap: https://venturebeat.com/news-sitemap.xml

# ── Default rules (all crawlers not listed below) ───────────
User-agent: *
Disallow: /search
Disallow: /_next/
Disallow: /api/
Disallow: /login
Disallow: /sponsored-posts

# ── Search engi
```

## Kesimpulan Awal

- Dokumen ini baru mencatat aturan `robots.txt` sebagai dasar discovery.
- Keputusan final tentang jalur discovery VentureBeat akan ditentukan setelah feed dan sitemap selesai diperiksa.
