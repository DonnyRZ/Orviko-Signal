# ANTARA Tekno - Robots

## Sumber

- `https://www.antaranews.com/robots.txt`

## Hasil Pemeriksaan

- Status HTTP: `200`
- Final URL: `https://www.antaranews.com/robots.txt`
- Content-Type: `text/plain`
- Jumlah grup user-agent yang terlihat: `6`
- Jumlah sitemap yang diumumkan: `0`

## Aturan untuk `User-agent: *`

- Jumlah blok wildcard yang terlihat: `1`

### Blok Wildcard 1

Allow:
- `/`
Disallow:
- `/ajax/*`
- `/ucnews/*`

## Sitemap yang Diumumkan

- Tidak ditemukan deklarasi sitemap di `robots.txt`.

## Preview Response

```text
User-agent: *
Disallow: /ajax/*
Disallow: /ucnews/*
Allow: /

User-agent: facebookexternalhit
Disallow: /api/
Allow: /

User-agent: Twitterbot
Disallow: /api/
Allow: /

User-agent: BLP_bbot/0.1
Disallow: /

User-agent: BLP_bbot
Disallow: /

User-agent: ClaudeBot
Disallow: /
```

## Kesimpulan Awal

- Dokumen ini baru mencatat aturan `robots.txt` sebagai dasar discovery.
- Keputusan final tentang jalur discovery ANTARA Tekno akan ditentukan setelah feed dan sitemap selesai diperiksa.
