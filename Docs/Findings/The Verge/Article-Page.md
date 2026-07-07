# The Verge - Article Page

## Sumber

- Audit batch dari feed:
  - `Docs/Findings/The Verge/Feed-Article-Audit.md`
  - `Docs/Findings/The Verge/Feed-Article-Audit.json`
- Audit cross-check dari news sitemap:
  - `Docs/Findings/The Verge/News-Sitemap-Article-Audit.md`
  - `Docs/Findings/The Verge/News-Sitemap-Article-Audit.json`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- field apa saja yang benar-benar tersedia di halaman artikel The Verge
- apakah field tersebut konsisten muncul
- apakah konten artikel tersedia di HTML awal
- apakah halaman artikel bergantung pada JavaScript untuk ekstraksi dasar

## 1. Metode Pemeriksaan

Pemeriksaan dilakukan dalam dua kelompok sampel:

- `10 artikel` dari feed `https://www.theverge.com/rss/index.xml`
- `18 artikel` dari `https://www.theverge.com/sitemaps/google_news`

Kedua kelompok diaudit dengan logika ekstraksi yang sama.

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

## 2. Hasil Audit dari Feed

### Jumlah Sampel

- `10 artikel`

### Konsistensi Field

Pada `10` artikel dari feed, hasilnya:

- `canonical_url`: `10/10`
- `title_tag`: `10/10`
- `og_title`: `10/10`
- `twitter_title`: `10/10`
- `meta_description`: `10/10`
- `published_at_meta`: `10/10`
- `json_ld_present`: `10/10`
- `news_article_json_ld`: `10/10`
- `og_image`: `10/10`
- `article_paragraphs_in_initial_html`: `10/10`

### Implikasi

- field penting halaman artikel terlihat sangat konsisten
- tidak ada field utama yang gagal muncul pada sampel feed ini

## 3. Hasil Audit dari News Sitemap

### Jumlah Sampel

- `18 artikel`

### Konsistensi Field

Pada `18` artikel dari `google_news`, hasilnya:

- `canonical_url`: `18/18`
- `title_tag`: `18/18`
- `og_title`: `18/18`
- `twitter_title`: `18/18`
- `meta_description`: `18/18`
- `published_at_meta`: `18/18`
- `json_ld_present`: `18/18`
- `news_article_json_ld`: `18/18`
- `og_image`: `18/18`
- `article_paragraphs_in_initial_html`: `18/18`

### Implikasi

- hasilnya konsisten penuh juga pada jalur discovery kedua
- ini memperkuat bahwa pola halaman artikel The Verge stabil

## 4. Arti Tiap Field yang Ditemukan

### `canonical_url`

- tersedia melalui tag canonical
- cocok dipakai untuk URL final artikel

### `title_tag`

- tersedia melalui tag `<title>`
- pada sampel mengikuti pola:
  - `Judul Artikel | The Verge`

### `og_title`

- tersedia melalui metadata Open Graph
- nilainya sejalan dengan judul artikel

### `twitter_title`

- tersedia melalui metadata Twitter
- pada sampel The Verge field ini konsisten muncul

### `meta_description`

- tersedia melalui `<meta name="description">`
- berisi ringkasan singkat artikel

### `published_at_meta`

- tersedia melalui `article:published_time`
- formatnya konsisten berupa ISO datetime

### `json_ld_present`

- blok JSON-LD tersedia di halaman

### `news_article_json_ld`

- JSON-LD bertipe `NewsArticle` tersedia
- ini menjadi sumber yang sangat kuat untuk metadata artikel

### `og_image`

- tersedia melalui metadata Open Graph
- cocok dipakai sebagai kandidat `thumbnail_url`

### `article_paragraphs_in_initial_html`

- teks artikel bisa ditemukan pada HTML awal
- pada The Verge, sumber paling stabilnya bukan `<p>` biasa, tetapi `NewsArticle.articleBody` di JSON-LD

## 5. Temuan Teknis Penting

### Konten Dasar Tersedia di HTML Awal

- pada sampel feed dan news sitemap, teks artikel dasar selalu tersedia tanpa menunggu render browser
- ini berarti halaman artikel The Verge tidak perlu JavaScript tambahan untuk mendapatkan teks dasar artikel

### JSON-LD Menjadi Sumber Konten yang Paling Stabil

- The Verge menyajikan `NewsArticle` JSON-LD secara konsisten
- field `articleBody` pada JSON-LD bisa dipakai untuk mengambil isi artikel dasar
- ini penting karena HTML awal The Verge tidak selalu mengandalkan paragraf `<p>` tradisional sebagai sumber termudah

### Metadata Head Sangat Lengkap

- selain JSON-LD, metadata head juga lengkap dan konsisten:
  - canonical
  - title
  - Open Graph
  - Twitter metadata
  - published time

## 6. Contoh Nyata dari Salah Satu Sampel

Salah satu artikel yang diperiksa:

- URL:
  - `https://www.theverge.com/science/961459/nasa-emergency-save-swift-observatory-katalyst-space-technologies`

Field yang berhasil diambil pada contoh ini:

- `canonical_url`
- `title_tag`
- `og_title`
- `twitter_title`
- `meta_description`
- `published_at_meta`
- `published_at_json_ld`
- `headline_json_ld`
- `og_image`
- `articleBody` dari JSON-LD

Contoh nilai yang terlihat:

- `title_tag`:
  - `NASA launched an emergency mission to stop the Swift Observatory from crashing to Earth | The Verge`
- `published_at_meta`:
  - `2026-07-04T19:06:27+00:00`
- `article_paragraph_source`:
  - `json_ld_articleBody`

## 7. Kesimpulan

- halaman artikel The Verge menunjukkan struktur yang sangat konsisten pada sampel feed dan news sitemap
- field penting untuk Orviko tersedia stabil:
  - canonical URL
  - title
  - meta description
  - published time
  - JSON-LD `NewsArticle`
  - Open Graph image
  - teks artikel dasar
- berbeda dari TechCrunch, The Verge juga konsisten menyediakan `twitter_title`
- untuk audit sumber The Verge, hasil ini cukup kuat untuk menyimpulkan bahwa halaman artikelnya mendukung ekstraksi field penting secara stabil
