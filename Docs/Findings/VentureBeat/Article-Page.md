# VentureBeat - Article Page

## Sumber

- `Docs/Findings/VentureBeat/RSS.md`
- `Docs/Findings/VentureBeat/Feed-Article-Audit.md`
- `Docs/Findings/VentureBeat/Sitemap.md`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- apakah halaman artikel VentureBeat bisa diakses dari URL yang benar-benar keluar dari source discovery yang usable
- apakah metadata dan konten artikel tersedia di initial HTML
- apakah audit halaman artikel gagal karena field hilang atau karena akses diblok

## 1. Jalur Discovery yang Dipakai

Pada VentureBeat:

- homepage biasa memberi `429` dan `Vercel Security Checkpoint`
- `sitemap.xml` dan `news-sitemap.xml` juga diblok checkpoint
- tetapi `https://venturebeat.com/feed` memberi RSS valid

Karena itu audit halaman artikel dilakukan dari URL artikel yang keluar dari feed yang memang berhasil diambil.

## 2. Hasil Audit Artikel Feed

Berdasarkan `Docs/Findings/VentureBeat/Feed-Article-Audit.md`:

- total artikel yang diaudit: `7`
- semua `7/7` request artikel memberi status `429`
- semua `7/7` halaman yang diterima bertitle `Vercel Security Checkpoint`

Akibatnya:

- canonical URL artikel asli tidak muncul
- `og:title`, `twitter:title`, `meta description`, `article:published_time`, `og:image` tidak tersedia
- JSON-LD artikel tidak tersedia
- paragraf artikel bermakna tidak tersedia

## 3. Makna Temuan Ini

Kesimpulan yang tepat bukan:

- "artikel VentureBeat tidak punya metadata"

Melainkan:

- "URL artikel VentureBeat yang berasal dari feed belum bisa diaudit secara valid karena halaman artikel diblok oleh checkpoint layer"

## 4. Implikasi untuk Orviko

Dalam konteks audit sumber data:

- feed VentureBeat usable untuk discovery URL
- tetapi halaman artikel VentureBeat belum usable untuk fetch artikel penuh dengan request Python biasa
- jadi source ini baru usable sebagian, belum end-to-end usable

## 5. Kesimpulan

- VentureBeat punya feed RSS yang valid dan bisa dipakai untuk menemukan URL artikel
- tetapi halaman artikel hasil feed saat ini tetap diblok oleh `Vercel Security Checkpoint`
- status fase article page untuk VentureBeat adalah:
  - `article-page audit blocked by checkpoint layer`
  - `overall source status: feed usable, article fetch blocked`
