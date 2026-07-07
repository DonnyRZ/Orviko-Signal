# DailySocial - Robots

## Sumber

- `https://news.dailysocial.id/robots.txt`

## Hasil Pemeriksaan

- Status HTTP: `200`
- Final URL: `https://news.dailysocial.id/robots.txt`
- Content-Type: `text/plain; charset=utf-8`
- Jumlah grup user-agent yang terlihat: `1`
- Jumlah sitemap yang diumumkan: `1`

## Aturan untuk `User-agent: *`

- Jumlah blok wildcard yang terlihat: `1`

### Blok Wildcard 1

Disallow:
- `/wp-json/`
- `/?rest_route=`

## Sitemap yang Diumumkan

- `https://news.dailysocial.id/sitemap_index.xml`

## Preview Response

```text
# START YOAST BLOCK
# ---------------------------
User-agent: *
Disallow: /wp-json/
Disallow: /?rest_route=

Sitemap: https://news.dailysocial.id/sitemap_index.xml
# ---------------------------
# END YOAST BLOCK
```

## Kesimpulan Awal

- Dokumen ini baru mencatat aturan `robots.txt` sebagai dasar discovery.
- Keputusan final tentang jalur discovery DailySocial akan ditentukan setelah feed dan sitemap selesai diperiksa.
