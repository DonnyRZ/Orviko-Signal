# Orviko Field Match

Dokumen ini mencocokkan field standar artikel Orviko MVP dengan field yang benar-benar terverifikasi pada tiap media berdasarkan findings di `Docs/Findings/`.

## Struktur Standar Orviko yang Dicocokkan

- `article_id`
- `source_id`
- `article_url`
- `title`
- `content_text`
- `card_summary`
- `thumbnail_url`
- `published_at`
- `category_id`
- `collected_at`

## Arti Status

- `direct`: field bisa diisi langsung dari source atau halaman artikel yang sudah terverifikasi
- `fallback`: field bisa diisi, tetapi perlu fallback dari field lain atau aturan Orviko
- `internal`: field bukan berasal dari media, tetapi dibentuk oleh sistem Orviko
- `blocked`: field belum bisa diandalkan karena audit article page atau discovery diblok

## Aturan Umum per Field Orviko

| Field Orviko | Sumber Umum |
| --- | --- |
| `article_id` | `internal` dari Orviko |
| `source_id` | `internal` dari Orviko, berupa ID media tetap |
| `article_url` | utamakan `canonical_url`, fallback ke link feed/sitemap |
| `title` | utamakan title halaman artikel, fallback ke `og:title`, `twitter:title`, JSON-LD, atau title feed |
| `content_text` | utamakan paragraf artikel di initial HTML, fallback ke `articleBody` JSON-LD bila lebih stabil |
| `card_summary` | utamakan `meta_description`, fallback ke ringkasan dari `content_text` |
| `thumbnail_url` | utamakan `og:image`, fallback ke image JSON-LD bila ada |
| `published_at` | utamakan meta atau JSON-LD, fallback ke tanggal feed |
| `category_id` | `internal` dari Orviko, dipetakan dari media/kanal |
| `collected_at` | `internal` dari Orviko saat proses ingest |

## Matriks Kecocokan per Media

| Media | `article_id` | `source_id` | `article_url` | `title` | `content_text` | `card_summary` | `thumbnail_url` | `published_at` | `category_id` | `collected_at` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TechCrunch | `internal` | `internal` `techcrunch` | `direct` dari canonical | `direct` dari title/`og:title`/JSON-LD | `direct` dari HTML awal | `direct` dari `meta_description` | `direct` dari `og:image` | `direct` dari meta, cross-check JSON-LD | `internal` | `internal` |
| The Verge | `internal` | `internal` `the_verge` | `direct` dari canonical | `direct` dari title/`og:title`/`twitter:title`/JSON-LD | `direct` dari `articleBody` JSON-LD | `direct` dari `meta_description` | `direct` dari `og:image` | `direct` dari meta, cross-check JSON-LD | `internal` | `internal` |
| Ars Technica | `internal` | `internal` `ars_technica` | `fallback` dari link feed, canonical belum terverifikasi | `fallback` dari title feed, title halaman diblok | `blocked` | `blocked` | `blocked` | `fallback` dari tanggal feed, field halaman diblok | `internal` | `internal` |
| BleepingComputer | `internal` | `internal` `bleepingcomputer` | `direct` dari canonical | `direct` dari title/`og:title`/`twitter:title` | `direct` dari HTML awal | `direct` dari `meta_description` | `direct` dari `og:image` | `fallback` ke JSON-LD, karena meta tidak tersedia konsisten | `internal` | `internal` |
| InfoQ | `internal` | `internal` `infoq` | `blocked` | `blocked` | `blocked` | `blocked` | `blocked` | `blocked` | `internal` | `internal` |
| VentureBeat | `internal` | `internal` `venturebeat` | `fallback` dari link feed, article page diblok | `fallback` dari title feed, title halaman diblok checkpoint | `blocked` | `blocked` | `blocked` | `fallback` dari tanggal feed, field halaman diblok | `internal` | `internal` |
| DailySocial | `internal` | `internal` `dailysocial` | `direct` dari canonical | `direct` dari title/`og:title` | `direct` dari HTML awal | `fallback` ke ringkasan dari `content_text`, karena `meta_description` tidak tersedia | `fallback` dari `og:image`, karena hanya `18/20` | `direct` dari meta, cross-check JSON-LD | `internal` | `internal` |
| CNBC Indonesia Tech | `internal` | `internal` `cnbc_indonesia_tech` | `direct` dari canonical | `direct` dari title/`og:title`/JSON-LD | `direct` dari HTML awal | `direct` dari `meta_description` | `direct` dari `og:image` | `direct` dari JSON-LD, karena meta `article:published_time` tidak tersedia | `internal` | `internal` |
| ANTARA Tekno | `internal` | `internal` `antara_tekno` | `direct` dari canonical | `direct` dari title/`og:title`/`twitter:title`/JSON-LD | `direct` dari HTML awal | `direct` dari `meta_description` | `direct` dari `og:image` | `direct` dari meta, cross-check JSON-LD | `internal` | `internal` |

## Ringkasan per Field Orviko

### `article_id`

- Tidak berasal dari media.
- Harus dibentuk oleh Orviko.

### `source_id`

- Tidak berasal dari media.
- Nilainya adalah ID tetap per media:
  - `techcrunch`
  - `the_verge`
  - `ars_technica`
  - `bleepingcomputer`
  - `infoq`
  - `venturebeat`
  - `dailysocial`
  - `cnbc_indonesia_tech`
  - `antara_tekno`

### `article_url`

- Stabil dan direct pada media usable yang article page-nya bisa diaudit.
- Untuk media yang article page-nya diblok, URL masih bisa diambil dari feed, tetapi canonical final belum terverifikasi.

### `title`

- Umumnya tersedia kuat.
- Masalah hanya pada media yang article page-nya diblok, sehingga title final halaman belum bisa diverifikasi dan sementara hanya bisa mengandalkan title feed.

### `content_text`

- Tersedia direct pada:
  - TechCrunch
  - The Verge
  - BleepingComputer
  - DailySocial
  - CNBC Indonesia Tech
  - ANTARA Tekno
- Belum usable pada:
  - Ars Technica
  - InfoQ
  - VentureBeat

### `card_summary`

- Bisa direct dari `meta_description` pada:
  - TechCrunch
  - The Verge
  - BleepingComputer
  - CNBC Indonesia Tech
  - ANTARA Tekno
- Perlu fallback ke ringkasan dari `content_text` pada:
  - DailySocial
- Belum usable pada:
  - Ars Technica
  - InfoQ
  - VentureBeat

### `thumbnail_url`

- Stabil pada sebagian besar media usable.
- Perlu fallback khusus pada DailySocial karena `og:image` tidak muncul di seluruh sampel.
- Belum usable pada media yang article page-nya diblok.

### `published_at`

- Direct dari meta +/atau JSON-LD pada mayoritas media usable.
- Perlu aturan khusus:
  - BleepingComputer: lebih aman dari JSON-LD
  - CNBC Indonesia Tech: lebih aman dari JSON-LD
  - Ars Technica dan VentureBeat: sementara hanya bisa dari feed jika tetap dipakai
  - InfoQ: belum usable

### `category_id`

- Tidak berasal langsung dari source.
- Harus dipetakan oleh Orviko berdasarkan media, kanal, atau aturan kategori internal.

### `collected_at`

- Tidak berasal dari source.
- Harus diisi oleh Orviko saat artikel dikoleksi.

## Kesimpulan

- Field Orviko yang benar-benar bergantung pada source adalah:
  - `article_url`
  - `title`
  - `content_text`
  - `card_summary`
  - `thumbnail_url`
  - `published_at`
- Field yang bersifat internal Orviko adalah:
  - `article_id`
  - `source_id`
  - `category_id`
  - `collected_at`
- Media yang paling siap untuk mapping penuh ke struktur Orviko adalah:
  - TechCrunch
  - The Verge
  - BleepingComputer
  - DailySocial
  - CNBC Indonesia Tech
  - ANTARA Tekno
- Media yang masih punya hambatan besar:
  - Ars Technica
  - InfoQ
  - VentureBeat
