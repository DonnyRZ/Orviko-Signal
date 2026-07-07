# BleepingComputer - Sitemap

## Sumber

- `https://www.bleepingcomputer.com/robots.txt`
- `http://www.bleepingcomputer.com/sitemap_index.xml.gz`
- hasil audit lanjutan:
  - `Docs/Findings/BleepingComputer/Sitemap-Index.md`
  - `Docs/Findings/BleepingComputer/Sitemap-Index.json`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- sitemap yang diumumkan oleh `robots.txt`
- bentuk root sitemap index
- format child sitemap
- child sitemap mana yang relevan untuk artikel berita

## 1. Sitemap yang Diumumkan di Robots

Pada `robots.txt`, BleepingComputer mengumumkan:

- `http://www.bleepingcomputer.com/sitemap_index.xml.gz`

Artinya:

- jalur sitemap utama situs ini jelas
- ada root index yang memang harus dibaca terlebih dulu

## 2. Root Sitemap Index

### URL

- `http://www.bleepingcomputer.com/sitemap_index.xml.gz`

### Status

- dapat diakses
- redirect ke:
  - `https://www.bleepingcomputer.com/sitemap_index.xml.gz`
- content type:
  - `application/x-gzip`
- setelah didekompres:
  - root tag = `sitemapindex`

### Jumlah Child Sitemap

- `24 child sitemap`

## 3. Bentuk Child Sitemap

Temuan pentingnya:

- child sitemap BleepingComputer bukan XML sitemap biasa
- child-nya berupa file `.txt.gz`
- isi file setelah didekompres adalah daftar URL per baris

Jadi:

- format root = `XML sitemap index`
- format child = `gzipped text URL list`

Ini berbeda dari TechCrunch dan The Verge, tetapi tetap usable untuk discovery.

## 4. Daftar Kelompok Child Sitemap

Child sitemap yang terlihat saat audit:

- `static.txt.gz`
- `forums.txt.gz`
- `topics1.txt.gz` sampai `topics12.txt.gz`
- `tutorials1.txt.gz`
- `glossary1.txt.gz`
- `startups1.txt.gz`
- `uninstall1.txt.gz`
- `virus-removal1.txt.gz`
- `downloads1.txt.gz`
- `news1.txt.gz`
- `deals1.txt.gz`
- `vpn1.txt.gz`
- `sysadmin1.txt.gz`

## 5. Makna Tiap Kelompok Besar

### `static.txt.gz`

- berisi halaman statis
- contoh:
  - homepage
  - changelog
  - write-for-bleepingcomputer
  - rss-feeds

### `forums.txt.gz`

- berisi daftar forum category
- contoh path dominan:
  - `/forums/f/...`

### `topics1` sampai `topics12`

- berisi topik forum individual
- contoh path dominan:
  - `/forums/t/...`
- masing-masing file besar
- contoh kapasitas:
  - `topics1.txt.gz`: `49000 URL`
  - `topics2.txt.gz`: `49000 URL`
  - dan seterusnya

### `tutorials1.txt.gz`

- berisi artikel tutorial
- contoh path:
  - `/tutorials/...`
- hasil audit:
  - `306 URL`

### `glossary1.txt.gz`

- berisi halaman glossary
- hasil audit:
  - `161 URL`

### `startups1.txt.gz`

- berisi entri startup/program yang berjalan saat boot
- hasil audit:
  - `26925 URL`

### `uninstall1.txt.gz`

- berisi halaman uninstall

### `virus-removal1.txt.gz`

- berisi halaman removal guide

### `downloads1.txt.gz`

- berisi halaman download

### `news1.txt.gz`

- ini child sitemap yang paling penting untuk discovery artikel berita
- hasil audit:
  - `22076 URL`
- top path group yang terlihat:
  - `security`: `16182`
  - `microsoft`: `3496`
  - `technology`: `491`
  - `google`: `457`
  - `software`: `436`
  - `apple`: `191`
  - `artificial-intelligence`: `178`
  - `government`: `160`
  - `legal`: `146`
  - `hardware`: `92`

### `deals1.txt.gz`

- berisi halaman deals

### `vpn1.txt.gz`

- berisi halaman VPN-related content

### `sysadmin1.txt.gz`

- berisi halaman sysadmin-related content

## 6. Jalur Discovery yang Paling Relevan untuk Orviko

Untuk kebutuhan artikel berita BleepingComputer, child yang paling relevan adalah:

- `news1.txt.gz`

Sedangkan child lain lebih cocok untuk kategori non-news atau area lain situs:

- forum
- tutorial
- glossary
- removal guide
- downloads
- deals
- sysadmin

## 7. Kesimpulan

- BleepingComputer punya sitemap yang jelas dan usable
- root sitemap berupa `sitemapindex` gzip
- child sitemap memakai format daftar URL `.txt.gz`, bukan XML
- `news1.txt.gz` adalah sumber paling penting untuk artikel berita
- struktur sitemap BleepingComputer jauh lebih eksplisit dan kaya daripada sekadar RSS karena memisahkan area situs ke kelompok URL yang berbeda
