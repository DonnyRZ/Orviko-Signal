# BleepingComputer - Article Page

## Sumber

- audit batch dari feed:
  - `Docs/Findings/BleepingComputer/Feed-Article-Audit.md`
  - `Docs/Findings/BleepingComputer/Feed-Article-Audit.json`
- audit cross-check dari child sitemap berita:
  - `Docs/Findings/BleepingComputer/News1-Article-Audit.md`
  - `Docs/Findings/BleepingComputer/News1-Article-Audit.json`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- field apa saja yang benar-benar tersedia di halaman artikel BleepingComputer
- apakah field tersebut konsisten muncul
- apakah konten artikel tersedia di HTML awal
- apakah ada field yang tidak stabil

## 1. Metode Pemeriksaan

Pemeriksaan dilakukan dalam dua kelompok sampel:

- `10 artikel` dari feed `https://www.bleepingcomputer.com/feed/`
- `20 artikel` dari `https://www.bleepingcomputer.com/sitemaps/news1.txt.gz`

Total sampel halaman artikel:

- `30 artikel`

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

## 2. Hasil Audit dari Feed

Pada `10` artikel dari feed, hasilnya:

- `canonical_url`: `10/10`
- `title_tag`: `10/10`
- `og_title`: `10/10`
- `twitter_title`: `10/10`
- `meta_description`: `10/10`
- `published_at_meta`: `0/10`
- `json_ld_present`: `10/10`
- `news_article_json_ld`: `9/10`
- `og_image`: `10/10`
- `article_paragraphs_in_initial_html`: `10/10`

## 3. Hasil Audit dari `news1.txt.gz`

Pada `20` artikel dari child sitemap berita, hasilnya:

- `canonical_url`: `20/20`
- `title_tag`: `20/20`
- `og_title`: `20/20`
- `twitter_title`: `20/20`
- `meta_description`: `20/20`
- `published_at_meta`: `0/20`
- `json_ld_present`: `20/20`
- `news_article_json_ld`: `18/20`
- `og_image`: `20/20`
- `article_paragraphs_in_initial_html`: `20/20`

## 4. Temuan Konsistensi

### Field yang sangat stabil

Pada kedua jalur sampel, field berikut konsisten tersedia:

- `canonical_url`
- `title_tag`
- `og_title`
- `twitter_title`
- `meta_description`
- `json_ld_present`
- `og_image`
- `article_paragraphs_in_initial_html`

### Field yang tidak stabil

#### `published_at_meta`

- tidak ditemukan pada seluruh sampel:
  - `0/10` di feed
  - `0/20` di `news1`

Artinya:

- BleepingComputer tidak layak diandalkan pada field `article:published_time` versi meta HTML, setidaknya pada audit ini

#### `news_article_json_ld`

- tersedia di sebagian besar sampel, tetapi tidak semua
  - `9/10` di feed
  - `18/20` di `news1`

Artinya:

- JSON-LD selalu ada, tetapi tidak selalu bertipe `NewsArticle`
- ada sebagian halaman yang memiliki blok JSON-LD namun bukan `NewsArticle`

## 5. Konten Artikel

Pada seluruh sampel:

- paragraf artikel tersedia di HTML awal
- jumlah paragraf meaningful berhasil ditemukan di semua artikel yang diaudit

Implikasinya:

- teks dasar artikel dapat diekstrak langsung dari HTML
- tidak terlihat kebutuhan JavaScript tambahan untuk isi artikel utama

## 6. Contoh Anomali yang Ditemukan

Ada artikel yang tetap punya:

- `title_tag`
- `og_title`
- `twitter_title`
- `meta_description`
- `og_image`
- paragraf artikel

tetapi tidak punya node `NewsArticle` yang terdeteksi.

Contoh yang muncul saat audit:

- `https://www.bleepingcomputer.com/news/security/consentfix-and-clickfix-how-microsoft-365-accounts-are-hijacked-in-3-seconds/`
- `https://www.bleepingcomputer.com/news/security/turning-indicators-into-intelligence-in-opencti-with-criminal-ip/`

Ini berarti:

- metadata halaman secara umum tetap kuat
- tetapi `NewsArticle` JSON-LD tidak bisa dianggap 100 persen konsisten

## 7. Kesimpulan

- halaman artikel BleepingComputer sangat kuat untuk ekstraksi metadata dasar dan isi artikel
- field yang paling stabil:
  - canonical URL
  - title
  - Open Graph title
  - Twitter title
  - meta description
  - Open Graph image
  - paragraf artikel di HTML awal
- `published_at_meta` tidak tersedia pada seluruh sampel
- `NewsArticle` JSON-LD ada di mayoritas artikel, tetapi tidak sepenuhnya konsisten
- untuk kebutuhan audit sumber Orviko, BleepingComputer mendukung ekstraksi artikel dengan kualitas yang baik, dengan catatan bahwa tanggal publikasi jangan bergantung pada meta `article:published_time`
