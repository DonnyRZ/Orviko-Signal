# The Verge - Sitemap

## Sumber

- `https://www.theverge.com/sitemaps/google_news`
- `https://www.theverge.com/sitemaps`
- Hasil audit lanjutan:
  - `Docs/Findings/The Verge/News-Sitemap.md`
  - `Docs/Findings/The Verge/Sitemap-Index.md`
  - `Docs/Findings/The Verge/Sitemap-Index.json`

## Ruang Lingkup Temuan

Dokumen ini membahas dua jalur sitemap yang berbeda:

- `google_news` sebagai sitemap berita
- `sitemaps` sebagai sitemap indeks

Keduanya bisa dipakai untuk discovery, tetapi fungsi dan isi datanya berbeda.

## 1. News Sitemap

### URL

- `https://www.theverge.com/sitemaps/google_news`

### Status

- dapat diakses
- berformat XML `urlset`
- bukan sitemap indeks
- isinya langsung daftar URL artikel

### Field yang Terlihat per Entry

Field yang terlihat konsisten pada entry yang diaudit:

- `loc`
- `news:name`
- `news:language`
- `news:publication_date`
- `news:title`

### Jumlah Entry yang Terlihat Saat Pemeriksaan

- `18 entry`

### Karakter Data

- fokus pada artikel yang sangat baru
- setiap item langsung memberi:
  - URL artikel
  - nama publikasi
  - bahasa
  - tanggal publikasi
  - judul
- top path group yang terlihat pada saat audit:
  - `tech`: `8`
  - `entertainment`: `3`
  - `policy`: `2`
  - `ai-artificial-intelligence`: `2`
  - `science`: `1`
  - `gadgets`: `1`
  - `column`: `1`

### Nilai untuk Orviko

- cocok untuk discovery artikel terbaru
- sudah menyediakan kandidat awal untuk:
  - `article_url`
  - `title`
  - `published_at`
  - `source_name`
- tidak menyediakan isi artikel penuh
- tetap perlu kunjungan ke halaman artikel

## 2. Sitemap Indeks

### URL

- `https://www.theverge.com/sitemaps`

### Status

- dapat diakses
- berformat XML `sitemapindex`
- tidak berisi artikel langsung
- berisi daftar sitemap turunan

### Fungsi Nyata

Setelah dicek penuh, fungsi `https://www.theverge.com/sitemaps` adalah:

- menjadi pintu masuk ke seluruh kelompok sitemap utama The Verge
- memecah discovery ke beberapa tipe URL yang berbeda
- memberi akses ke arsip artikel yang jauh lebih luas daripada `google_news`

Jadi ini bukan sitemap artikel tunggal, melainkan peta induk sitemap.

## 3. Hasil Audit Penuh Sitemap Turunan

### Jumlah Child Sitemap

- `198 child sitemap`

### Komposisi Utama

Dari `198` child sitemap yang diaudit:

- `184` sitemap bulanan `entries`
- `11` sitemap `video`
- `1` sitemap `groups`
- `1` sitemap `authors`
- `1` sitemap `google_news`

### Pola Nyata yang Ditemukan

#### a. Monthly entry sitemap

Contoh child sitemap:

- `https://www.theverge.com/sitemaps/entries/2026/7`
- `https://www.theverge.com/sitemaps/entries/2026/6`

Karakter utamanya:

- berisi URL artikel langsung
- tersusun per bulan
- rentang yang terlihat pada audit berjalan dari `2026/7` sampai `2011/4`
- ini adalah jalur paling penting untuk discovery arsip artikel The Verge

Contoh hasil nyata:

- `entries/2026/7`: `102 entry`
  - top group:
    - `tech`: `41`
    - `games`: `15`
    - `entertainment`: `10`
    - `ai-artificial-intelligence`: `8`
    - `gadgets`: `7`
- `entries/2026/6`: `1135 entry`
  - top group:
    - `tech`: `384`
    - `gadgets`: `134`
    - `games`: `132`
    - `ai-artificial-intelligence`: `123`
    - `entertainment`: `101`

Implikasinya:

- sitemap bulanan ini jauh lebih kaya daripada news sitemap
- coverage-nya tidak hanya `news`, tetapi juga section lain seperti `games`, `gadgets`, `policy`, `science`, `podcast`, dan lain-lain

#### b. Groups sitemap

URL:

- `https://www.theverge.com/sitemaps/groups`

Karakter:

- `375 entry`
- berisi halaman group / category / topic
- bukan artikel langsung

Contoh URL:

- `https://www.theverge.com/news`
- `https://www.theverge.com/science`
- `https://www.theverge.com/tech`
- `https://www.theverge.com/entertainment`

#### c. Authors sitemap

URL:

- `https://www.theverge.com/sitemaps/authors`

Karakter:

- `897 entry`
- seluruhnya path `authors`
- bukan artikel langsung

Contoh URL:

- `https://www.theverge.com/authors/tina-nguyen`
- `https://www.theverge.com/authors/alexandria-watts`

#### d. Video sitemap

Contoh URL:

- `https://www.theverge.com/sitemaps/video/1`

Karakter:

- child `video` berjumlah `11`
- contoh `video/1` berisi `874 entry`
- isinya tidak murni path `/video/`
- terdapat campuran `podcast`, `tech`, `news`, `reviews`, `ai-artificial-intelligence`, serta path bertahun seperti `2024` dan `2023`

Implikasinya:

- nama sitemap `video` tidak berarti semua URL berbentuk `/video/...`
- perlu perlakuan hati-hati bila nanti dipakai sebagai sumber discovery

## 4. Perbedaan Fungsi `google_news` dan `sitemaps`

### `google_news`

- kecil
- fokus pada artikel sangat baru
- memberi metadata berita yang lebih eksplisit

### `sitemaps`

- besar
- berisi banyak sitemap turunan
- membuka akses ke arsip artikel dan tipe halaman lain

Jadi:

- jika tujuan utamanya discovery artikel terbaru, `google_news` sangat berguna
- jika tujuan utamanya coverage arsip dan lanskap URL yang luas, `sitemaps` jauh lebih penting

## 5. Kesimpulan

- The Verge punya `news sitemap` yang langsung usable untuk artikel terbaru
- The Verge juga punya `sitemap index` yang besar dan benar-benar penting untuk discovery arsip
- child sitemap yang paling relevan untuk artikel adalah kelompok `entries/<year>/<month>`
- sitemap `groups` dan `authors` bukan artikel langsung
- sitemap `video` perlu diperlakukan sebagai sumber campuran, bukan otomatis artikel berita biasa
- untuk audit sumber The Verge, discovery lewat sitemap sudah cukup jelas:
  - `google_news` untuk artikel baru
  - `entries/<year>/<month>` untuk coverage arsip artikel
