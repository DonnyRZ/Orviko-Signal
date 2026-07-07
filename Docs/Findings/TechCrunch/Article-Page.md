# TechCrunch - Article Page

## Sumber

- Audit batch dari RSS:
  - `Docs/Findings/TechCrunch/Feed-Article-Audit.md`
  - `Docs/Findings/TechCrunch/Feed-Article-Audit.json`
  - `Docs/Findings/TechCrunch/Feed-Article-Audit.csv`
- Audit cross-check dari news sitemap:
  - `Docs/Findings/TechCrunch/News-Sitemap-Article-Audit.md`
  - `Docs/Findings/TechCrunch/News-Sitemap-Article-Audit.json`
  - `Docs/Findings/TechCrunch/News-Sitemap-Article-Audit.csv`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- field apa saja yang benar-benar tersedia di halaman artikel TechCrunch
- apakah field tersebut konsisten muncul
- apakah konten artikel tersedia di HTML awal
- apakah halaman artikel bergantung pada JavaScript untuk ekstraksi dasar

## 1. Metode Pemeriksaan

Pemeriksaan dilakukan dalam dua kelompok sampel:

- `20 artikel` pertama dari `RSS`
- `8 artikel` dari `news-sitemap.xml`

Kedua kelompok ini diaudit dengan logika ekstraksi yang sama, lalu dibandingkan hasilnya.

Field yang diperiksa:

- `canonical_url`
- `title_tag`
- `og_title`
- `twitter_title`
- `meta_description`
- `published_at_meta`
- `json_ld_present`
- `news_article_json_ld`
- `og_image`
- `article_paragraphs_in_initial_html`

Catatan:

- beberapa nama di atas adalah metadata asli dari halaman web
- beberapa lainnya adalah indikator audit internal untuk memeriksa keberadaan metadata atau konten

## 2. Hasil Audit dari RSS

### Jumlah Sampel

- `20 artikel`

### Konsistensi Field

Pada `20` artikel pertama dari RSS, hasilnya:

- `canonical_url`: `20/20`
- `title_tag`: `20/20`
- `og_title`: `20/20`
- `twitter_title`: `0/20`
- `meta_description`: `20/20`
- `published_at_meta`: `20/20`
- `json_ld_present`: `20/20`
- `news_article_json_ld`: `20/20`
- `og_image`: `20/20`
- `article_paragraphs_in_initial_html`: `20/20`

### Implikasi

- field penting halaman artikel terlihat sangat konsisten
- `twitter_title` tidak tersedia pada sampel ini, sehingga tidak layak dianggap field yang bisa diandalkan

## 3. Hasil Audit dari News Sitemap

### Jumlah Sampel

- `8 artikel`

### Konsistensi Field

Pada `8` artikel dari `news-sitemap.xml`, hasilnya:

- `canonical_url`: `8/8`
- `title_tag`: `8/8`
- `og_title`: `8/8`
- `twitter_title`: `0/8`
- `meta_description`: `8/8`
- `published_at_meta`: `8/8`
- `json_ld_present`: `8/8`
- `news_article_json_ld`: `8/8`
- `og_image`: `8/8`
- `article_paragraphs_in_initial_html`: `8/8`

### Implikasi

- hasilnya identik dengan audit RSS
- ini memperkuat bahwa pola halaman artikel TechCrunch stabil setidaknya pada dua jalur discovery berbeda

## 4. Arti Tiap Field yang Ditemukan

### `canonical_url`

- tersedia melalui tag canonical pada HTML
- cocok dipakai untuk URL final artikel

### `title_tag`

- tersedia melalui tag `<title>`
- berisi judul halaman
- pada sampel, formatnya mengikuti pola:
  - `Judul Artikel | TechCrunch`

### `og_title`

- tersedia melalui metadata Open Graph
- nilainya konsisten dengan judul halaman

### `meta_description`

- tersedia melalui `<meta name="description">`
- berisi ringkasan singkat artikel
- ini bukan isi artikel penuh

### `published_at_meta`

- tersedia melalui metadata artikel di HTML
- format yang terlihat konsisten adalah ISO datetime
- contoh:
  - `2026-07-04T20:55:25+00:00`

### `json_ld_present`

- blok JSON-LD tersedia di halaman

### `news_article_json_ld`

- JSON-LD bertipe `NewsArticle` tersedia
- ini penting karena memberi sinyal struktur artikel yang kuat untuk ekstraksi metadata

### `og_image`

- tersedia melalui metadata Open Graph
- cocok dipakai sebagai kandidat `thumbnail_url`

### `article_paragraphs_in_initial_html`

- paragraf artikel sudah muncul di HTML awal
- ini berarti teks dasar artikel tidak harus menunggu render JavaScript

## 5. Temuan Teknis Penting

### Konten Tersedia di HTML Awal

- pada seluruh sampel RSS dan news sitemap, paragraf artikel berhasil ditemukan di HTML awal
- ini berarti:
  - `content_text` dapat diekstrak langsung dari HTML
  - kebutuhan JavaScript untuk teks artikel dasar tidak terlihat

### JSON-LD Konsisten

- seluruh sampel memiliki JSON-LD
- seluruh sampel juga memiliki node `NewsArticle`
- ini memberi sumber metadata tambahan untuk:
  - judul
  - tanggal publikasi
  - image
  - struktur artikel

### `twitter_title` Tidak Konsisten Bahkan Tidak Muncul

- pada seluruh sampel yang diaudit, `twitter_title` tidak ditemukan
- karena itu, field ini sebaiknya tidak dijadikan sandaran utama

## 6. Contoh Nyata dari Salah Satu Sampel

Salah satu artikel yang diperiksa:

- URL:
  - `https://techcrunch.com/2026/07/04/new-google-commercial-imagines-a-declaration-of-independence-written-with-help-from-ai/`

Field yang berhasil diambil pada contoh ini:

- `canonical_url`
- `title_tag`
- `og_title`
- `meta_description`
- `published_at_meta`
- `published_at_json_ld`
- `headline_json_ld`
- `og_image`
- paragraf artikel

Contoh nilai yang terlihat:

- `title_tag`:
  - `New Google commercial imagines a Declaration of Independence written with help from AI | TechCrunch`
- `published_at_meta`:
  - `2026-07-04T20:55:25+00:00`
- `og_image`:
  - `https://techcrunch.com/wp-content/uploads/2026/07/google-declaration-of-independence.jpg?w=1200`

## 7. Kesimpulan

- halaman artikel TechCrunch menunjukkan struktur yang konsisten pada sampel dari `RSS` dan `news sitemap`
- field penting untuk Orviko tersedia stabil:
  - canonical URL
  - title
  - meta description
  - published time
  - JSON-LD
  - Open Graph image
  - teks artikel di HTML awal
- `twitter_title` tidak tersedia pada seluruh sampel yang diperiksa
- untuk audit sumber TechCrunch, hasil ini sudah cukup kuat untuk menyimpulkan bahwa halaman artikel TechCrunch mendukung ekstraksi field penting secara konsisten
