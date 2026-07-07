# Ars Technica - Sitemap

## Sumber

- `https://arstechnica.com/robots.txt`
- endpoint kandidat sitemap yang diuji lewat script:
  - `https://arstechnica.com/news-sitemap.xml`
  - `https://arstechnica.com/sitemap.xml`
  - `https://arstechnica.com/sitemap_index.xml`
  - `https://arstechnica.com/wp-sitemap.xml`
- hasil audit:
  - `Docs/Findings/Ars Technica/Sitemap-Probe.md`
  - `Docs/Findings/Ars Technica/Sitemap-Probe.json`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- apakah Ars Technica mengumumkan sitemap lewat `robots.txt`
- apakah endpoint sitemap umum tersedia dan usable
- apakah ada sitemap index publik yang bisa dipakai untuk discovery

## 1. Hasil dari `robots.txt`

- `robots.txt` dapat diakses
- isi response kosong
- tidak ada deklarasi sitemap
- tidak ada aturan wildcard yang bisa dipakai sebagai petunjuk discovery

Implikasinya:

- `robots.txt` Ars Technica tidak membantu menemukan sitemap

## 2. Endpoint Sitemap Kandidat yang Dicek

Endpoint yang diuji:

- `https://arstechnica.com/news-sitemap.xml`
- `https://arstechnica.com/sitemap.xml`
- `https://arstechnica.com/sitemap_index.xml`
- `https://arstechnica.com/wp-sitemap.xml`

## 3. Hasil Nyata dari Probe

Keempat endpoint di atas tidak memberikan XML sitemap yang valid.

Hasil yang konsisten saat audit:

- status parsing: gagal
- error parser: `no element found: line 1, column 0`
- content type response: `text/html; charset=UTF-8`

Ini berarti:

- endpoint tersebut bukan mengembalikan sitemap XML yang bisa langsung dipakai
- setidaknya pada audit ini, tidak terlihat sitemap publik yang usable melalui jalur umum

## 4. Apakah Ada Sitemap Index Publik yang Bisa Dipakai?

Berdasarkan endpoint yang diperiksa:

- belum ditemukan `sitemap index` publik yang valid
- belum ditemukan `news sitemap` publik yang valid
- belum ditemukan `wp-sitemap` publik yang valid

Jadi untuk saat ini:

- tidak ada bukti bahwa Ars Technica menyediakan sitemap publik yang bisa langsung dipakai lewat endpoint umum standar

## 5. Implikasi untuk Discovery Orviko

Untuk Ars Technica, discovery yang sudah terbukti hidup saat audit ini adalah feed:

- `https://arstechnica.com/feed/`
- `https://feeds.arstechnica.com/arstechnica/index`

Sebaliknya:

- sitemap publik belum terbukti tersedia atau usable

## 6. Kesimpulan

- `robots.txt` Ars Technica kosong dan tidak mengumumkan sitemap
- endpoint sitemap umum yang diuji tidak mengembalikan XML yang valid
- sampai tahap audit ini, belum ditemukan sitemap publik Ars Technica yang usable
- jalur discovery yang benar-benar terverifikasi saat ini adalah RSS feed, bukan sitemap
