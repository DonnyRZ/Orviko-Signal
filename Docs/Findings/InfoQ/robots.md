# InfoQ - Robots

## Sumber

- `https://www.infoq.com/robots.txt`

## Hasil Pemeriksaan

- Mode sumber: `manual`
- Status HTTP: `manual`
- Final URL: `https://www.infoq.com/robots.txt`
- Content-Type: `text/plain; charset=UTF-8`
- Jumlah grup user-agent yang terlihat: `9`
- Jumlah sitemap yang diumumkan: `1`

## Aturan untuk `User-agent: *`

- Jumlah blok wildcard yang terlihat: `1`

### Blok Wildcard 1

Disallow:
- `/metrics/ajaxMetricsLogAction.action`
- `/fr/Flash`
- `/br/Decorators`
- `/jp/Flash`
- `/social/`
- `/fr/social/`
- `/br/social/`
- `/cn/social/`
- `/jp/social/`
- `/cn/`
- `/url/`
- `/vendorcontent/`
- `/scripts/`
Aturan lain:
- `crawl-delay: 3`

## Sitemap yang Diumumkan

- `https://www.infoq.com/sitemap.xml`

## Preview Response

```text
Sitemap: https://www.infoq.com/sitemap.xml

User-agent: *
Disallow: /metrics/ajaxMetricsLogAction.action
Disallow: /fr/Flash
Disallow: /br/Decorators
Disallow: /jp/Flash
Disallow: /social/
Disallow: /fr/social/
Disallow: /br/social/
Disallow: /cn/social/
Disallow: /jp/social/
Disallow: /cn/
Disallow: /url/
Disallow: /vendorcontent/
Disallow: /scripts/
Crawl-delay: 3

User-agent: rogerbot
Disallow: /metrics/ajaxMetricsLogAction.action
Disallow: /CN1
Disallow: /fr/Flash
Disallow: /br/Decorators
Di
```

## Kesimpulan Awal

- Dokumen ini baru mencatat aturan `robots.txt` sebagai dasar discovery.
- Jika mode sumber adalah `manual`, berarti isi robots berasal dari verifikasi manual pengguna lalu diparse ulang oleh script.
- Keputusan final tentang jalur discovery InfoQ akan ditentukan setelah feed dan sitemap selesai diperiksa.

## Catatan Raw

- Raw `robots.txt` disimpan terpisah untuk referensi audit.
