# VentureBeat - Sitemap

## Sumber

- `https://venturebeat.com/robots.txt`
- `https://venturebeat.com/sitemap.xml`
- `https://venturebeat.com/news-sitemap.xml`
- hasil audit:
  - `Docs/Findings/VentureBeat/Sitemap-Index.md`
  - `Docs/Findings/VentureBeat/News-Sitemap.md`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- sitemap apa saja yang diumumkan di `robots.txt`
- apakah sitemap utama dan news sitemap benar-benar bisa diambil oleh script
- apakah jalur sitemap usable untuk discovery otomatis

## 1. Sitemap yang Diumumkan

`robots.txt` VentureBeat mengumumkan dua endpoint resmi:

- `https://venturebeat.com/sitemap.xml`
- `https://venturebeat.com/news-sitemap.xml`

Ini penting karena secara deklaratif VentureBeat memang menyediakan dua jalur sitemap.

## 2. Hasil Audit `sitemap.xml`

Berdasarkan `Docs/Findings/VentureBeat/Sitemap-Index.md`:

- status HTTP: `429`
- content type: `text/html; charset=utf-8`
- title halaman mengarah ke pola `Vercel Security Checkpoint`

Artinya:

- root sitemap utama tidak mengembalikan XML sitemap
- script tidak sampai ke tahap membaca child sitemap
- jadi struktur isi `sitemap.xml` belum bisa diverifikasi karena diblok checkpoint

## 3. Hasil Audit `news-sitemap.xml`

Berdasarkan `Docs/Findings/VentureBeat/News-Sitemap.md`:

- status HTTP: `429`
- content type: `text/html; charset=utf-8`
- response juga berupa `Vercel Security Checkpoint`

Artinya:

- news sitemap juga tidak mengembalikan XML yang bisa dipakai
- jalur sitemap berita terbaru tidak usable untuk fetch otomatis biasa

## 4. Implikasi untuk Discovery

Dalam kondisi audit saat ini:

- VentureBeat memang mendeklarasikan sitemap
- tetapi kedua sitemap resmi yang diumumkan tidak bisa dipakai oleh script biasa
- karena itu discovery berbasis sitemap belum usable untuk VentureBeat

## 5. Kesimpulan

- `robots.txt` VentureBeat valid dan mengumumkan dua sitemap resmi
- `sitemap.xml` diblok oleh `Vercel Security Checkpoint`
- `news-sitemap.xml` juga diblok oleh `Vercel Security Checkpoint`
- status fase sitemap untuk VentureBeat adalah:
  - `sitemap declared, but automated access blocked by checkpoint layer`
