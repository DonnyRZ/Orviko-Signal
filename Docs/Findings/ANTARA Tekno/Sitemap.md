# ANTARA Tekno - Sitemap

## Sumber

- `https://www.antaranews.com/robots.txt`
- hasil probe sitemap:
  - `Docs/Findings/ANTARA Tekno/Sitemap-Probe.md`
  - `Docs/Findings/ANTARA Tekno/Sitemap-Probe.json`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- apakah ANTARA mengumumkan sitemap lewat `robots.txt`
- apakah endpoint sitemap umum tersedia
- apakah jalur sitemap usable untuk discovery otomatis

## 1. Hasil dari `robots.txt`

`robots.txt` ANTARA:

- valid dan bisa diambil
- tidak mengumumkan sitemap apa pun

Jadi discovery sitemap tidak bisa dimulai dari deklarasi resmi di `robots.txt`.

## 2. Endpoint Sitemap Kandidat yang Dicek

Endpoint yang diuji:

- `https://www.antaranews.com/sitemap.xml`
- `https://www.antaranews.com/sitemap_index.xml`
- `https://www.antaranews.com/news-sitemap.xml`
- `https://www.antaranews.com/sitemap-index.xml`
- `https://www.antaranews.com/sitemaps.xml`

## 3. Hasil Nyata dari Probe

Semua endpoint kandidat di atas memberi hasil yang sama:

- status HTTP: `404`
- content type: `text/html; charset=UTF-8`
- body response: halaman HTML biasa, bukan XML sitemap

Artinya:

- tidak ditemukan sitemap publik pada endpoint umum yang diuji
- tidak ditemukan sitemap index
- tidak ditemukan news sitemap

## 4. Implikasi untuk Discovery

Dalam kondisi audit saat ini:

- ANTARA tidak memberi petunjuk sitemap di `robots.txt`
- endpoint sitemap umum juga tidak tersedia
- jalur sitemap tidak bisa dijadikan dasar discovery untuk media ini

## 5. Kesimpulan

- untuk fase ini, ANTARA tidak menunjukkan sitemap publik yang usable
- status fase sitemap adalah:
  - `no declared sitemap and no usable public sitemap found on common endpoints`
