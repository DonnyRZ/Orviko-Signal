# Ars Technica - Article Page

## Sumber

- audit batch dari feed:
  - `Docs/Findings/Ars Technica/Feed-Article-Audit.md`
  - `Docs/Findings/Ars Technica/Feed-Article-Audit.json`
- diagnosis response halaman artikel:
  - `Docs/Findings/Ars Technica/Article-Response-Diagnosis.md`
  - `Docs/Findings/Ars Technica/Article-Response-Diagnosis.json`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- apakah halaman artikel Ars Technica bisa diambil oleh request script biasa
- apakah field artikel benar-benar bisa diekstrak dari response yang diterima
- apakah kegagalan ekstraksi terjadi karena field tidak ada, atau karena halaman tidak benar-benar diberikan

## 1. Metode Pemeriksaan

Pemeriksaan dilakukan terhadap:

- `10 artikel` pertama dari feed `https://arstechnica.com/feed/`

Field yang dicoba untuk diaudit:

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

Selain itu dilakukan diagnosis response mentah terhadap satu artikel pertama dari feed.

## 2. Hasil Audit Batch

Pada `10` artikel yang diperiksa, hasilnya:

- `canonical_url`: `0/10`
- `title_tag`: `0/10`
- `og_title`: `0/10`
- `twitter_title`: `0/10`
- `meta_description`: `0/10`
- `published_at_meta`: `0/10`
- `json_ld_present`: `0/10`
- `news_article_json_ld`: `0/10`
- `og_image`: `0/10`
- `article_paragraphs_in_initial_html`: `0/10`

Kalau dilihat sekilas, hasil ini tampak seperti semua field hilang. Tetapi diagnosis response mentah menunjukkan penyebab yang berbeda.

## 3. Diagnosis Response Mentah

Satu artikel sampel dari feed diuji langsung dan hasilnya:

- status HTTP: `202`
- final URL tetap mengarah ke halaman artikel asli
- content length: `0 byte`
- content type: `text/html; charset=UTF-8`
- header penting:
  - `x-amzn-waf-action: challenge`

Artinya:

- server Ars Technica tidak memberikan HTML artikel yang sesungguhnya ke request script ini
- yang terjadi adalah challenge dari AWS WAF
- karena body response kosong, extractor tidak punya data untuk membaca metadata maupun isi artikel

## 4. Makna Temuan Ini

Jadi kesimpulan yang tepat bukan:

- “field artikel Ars Technica tidak ada”

Melainkan:

- “field artikel Ars Technica tidak bisa diverifikasi dari request script biasa karena response artikel diblokir oleh challenge”

Ini perbedaan yang sangat penting.

## 5. Implikasi untuk Orviko

Dalam konteks audit sumber data:

- feed Ars Technica terbukti bisa diambil
- tetapi halaman artikel Ars Technica belum bisa diekstrak lewat request sederhana berbasis script
- selama challenge ini aktif, field halaman artikel seperti title metadata, JSON-LD, image, dan content text belum bisa dianggap tersedia untuk pipeline fetch biasa

## 6. Kesimpulan

- audit artikel dari feed gagal mendapatkan field halaman artikel
- penyebabnya bukan terbukti karena field hilang, tetapi karena halaman artikel merespons `AWS WAF challenge`
- bukti utama:
  - status `202`
  - body `0 byte`
  - header `x-amzn-waf-action: challenge`
- jadi status Ars Technica saat ini adalah:
  - feed usable
  - article page extraction belum usable untuk request script biasa
