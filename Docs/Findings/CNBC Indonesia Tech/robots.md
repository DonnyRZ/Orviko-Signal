# CNBC Indonesia Tech - Robots

## Sumber

- `https://www.cnbcindonesia.com/robots.txt`

## Hasil Pemeriksaan

- Status HTTP: `200`
- Final URL: `https://www.cnbcindonesia.com/robots.txt`
- Content-Type: `text/plain`
- Jumlah grup user-agent yang terlihat: `2`
- Jumlah sitemap yang diumumkan: `1`

## Aturan untuk `User-agent: *`

- Jumlah blok wildcard yang terlihat: `1`

### Blok Wildcard 1

Allow:
- `/`

## Sitemap yang Diumumkan

- `https://www.cnbcindonesia.com/sitemap.xml`

## Preview Response

```text
User-agent: Googlebot
Disallow: */embed
Disallow: */logout
Disallow: */search
Disallow: */?
Disallow: /*?
Disallow: */4905536
Disallow: */api$
Disallow: */api/
Disallow: */partner
Disallow: /*/indeks/*/
Disallow: /indeks/* 

User-agent: *
Allow: /

Sitemap: https://www.cnbcindonesia.com/sitemap.xml
```

## Kesimpulan Awal

- Dokumen ini baru mencatat aturan `robots.txt` sebagai dasar discovery.
- Keputusan final tentang jalur discovery CNBC Indonesia Tech akan ditentukan setelah feed dan sitemap selesai diperiksa.
