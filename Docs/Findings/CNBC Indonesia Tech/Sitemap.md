# CNBC Indonesia Tech - Sitemap

## Sumber

- `https://www.cnbcindonesia.com/robots.txt`
- hasil audit indeks sitemap:
  - `Docs/Findings/CNBC Indonesia Tech/Sitemap-Index.md`
  - `Docs/Findings/CNBC Indonesia Tech/Sitemap-Index.json`
- hasil audit sitemap khusus kanal Tech:
  - `Docs/Findings/CNBC Indonesia Tech/Tech-Sitemaps.md`
  - `Docs/Findings/CNBC Indonesia Tech/Tech-Sitemaps.json`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- sitemap apa yang diumumkan di `robots.txt`
- apakah `sitemap.xml` benar-benar usable
- apakah kanal Tech punya child sitemap yang jelas
- field apa yang tersedia di masing-masing sitemap Tech

## 1. Root Sitemap

`robots.txt` CNBC Indonesia mengumumkan:

- `https://www.cnbcindonesia.com/sitemap.xml`

Audit menunjukkan bahwa:

- `sitemap.xml` valid dan berbentuk `sitemapindex`
- root index berisi `38` child sitemap
- semua child sitemap yang diaudit berhasil diambil

Artinya:

- discovery berbasis sitemap pada CNBC Indonesia usable
- struktur sumber cukup besar dan memang perlu dianalisis dulu sebelum lanjut

## 2. Kanal Tech di Dalam Sitemap Index

Di dalam root index, kanal Tech muncul jelas lewat empat child sitemap:

- `https://www.cnbcindonesia.com/tech/sitemap_news.xml`
- `https://www.cnbcindonesia.com/tech/sitemap_image.xml`
- `https://www.cnbcindonesia.com/tech/sitemap_video.xml`
- `https://www.cnbcindonesia.com/tech/sitemap_web.xml`

Ini memberi pemisahan sumber yang rapi berdasarkan tipe data.

## 3. Perbedaan Struktur Empat Sitemap Tech

Berdasarkan `Docs/Findings/CNBC Indonesia Tech/Tech-Sitemaps.md`:

- `sitemap_news.xml`
  - `100` URL
  - semua item punya blok `news:news`
  - tersedia `publication`, `publication_date`, dan `news:title`
- `sitemap_image.xml`
  - `100` URL
  - semua item punya blok `image:image`
  - tersedia `image:loc`
- `sitemap_video.xml`
  - `100` URL
  - semua item punya blok `video:video`
  - tersedia `video:title` dan `video:description`
- `sitemap_web.xml`
  - `100` URL
  - hanya daftar URL biasa tanpa field tambahan

## 4. Implikasi untuk Discovery

Dalam konteks sumber data:

- `tech/sitemap_news.xml` adalah sitemap Tech paling kaya untuk discovery artikel berita
- `tech/sitemap_web.xml` berguna sebagai daftar URL polos
- `tech/sitemap_image.xml` khusus metadata gambar
- `tech/sitemap_video.xml` khusus metadata video

Jadi untuk audit artikel teks, sumber paling relevan adalah:

- `tech/sitemap_news.xml`

## 5. Kesimpulan

- CNBC Indonesia punya root sitemap yang valid dan usable
- root sitemap berbentuk indeks besar dengan `38` child sitemap
- kanal Tech punya empat child sitemap terpisah berdasarkan tipe data
- status fase sitemap untuk CNBC Indonesia Tech adalah:
  - `sitemap discovery usable`
  - `tech child sitemaps clearly structured by data type`
