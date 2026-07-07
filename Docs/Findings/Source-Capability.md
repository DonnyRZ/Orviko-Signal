# Source Capability

Dokumen ini merangkum capability final tiap media berdasarkan findings detail di folder `Docs/Findings/`.

## TechCrunch

1. `Nama media`
- `TechCrunch`

2. `source_id`
- `techcrunch`

3. `URL/domain sumber`
- `https://techcrunch.com/`

4. `Fokus media`
- Startup, pendanaan, AI, bisnis teknologi.

5. `Discovery artikel`
- RSS/Atom tersedia: `Ya`, RSS valid di `https://techcrunch.com/feed/`
- News sitemap tersedia: `Ya`, `https://techcrunch.com/news-sitemap.xml`
- XML sitemap tersedia: `Ya`, root `https://techcrunch.com/sitemap.xml` bertipe `sitemapindex`
- Metode discovery utama yang dipakai: `news-sitemap.xml` untuk artikel news terbaru, RSS sebagai jalur discovery tambahan

6. `Kemampuan ekstraksi field`
- Canonical URL tersedia: `Ya`
- `title` diambil dari mana: tag `<title>`, `og:title`, dan JSON-LD
- `published_at` diambil dari mana: meta `article:published_time`, dengan cross-check JSON-LD
- `thumbnail_url` diambil dari mana: `og:image`
- `content_text` diambil dari mana: paragraf artikel di initial HTML
- JSON-LD tersedia atau tidak: `Ya`, `NewsArticle` konsisten
- Open Graph tersedia atau tidak: `Ya`
- Konten tersedia di HTML awal atau tidak: `Ya`
- Perlu JavaScript atau tidak: `Tidak`

7. `Batasan sumber`
- Robots mengizinkan atau tidak: `Ya`, sitemap diumumkan di `robots.txt`
- Login diperlukan atau tidak: `Tidak terlihat diperlukan`
- Paywall ada atau tidak: `Tidak terlihat pada audit ini`
- Label sponsor bisa dikenali atau tidak: `Ya, parsial`, karena sitemap indeks memuat jalur `/sponsor/`
- Catatan struktur khusus bila ada: root sitemap sangat besar dan memuat banyak tipe URL non-artikel, jadi tidak cocok dipakai mentah sebagai jalur utama discovery news

8. `Hasil audit`
- Jumlah sampel dicek: `20` artikel dari RSS, `8` artikel dari news sitemap
- Keberhasilan ekstraksi field penting: stabil untuk canonical URL, title, meta description, published time, JSON-LD, og:image, dan content text; `twitter_title` tidak tersedia
- Masalah yang ditemukan: `twitter_title` tidak layak dijadikan field andalan
- Status akhir audit: `usable`

## The Verge

1. `Nama media`
- `The Verge`

2. `source_id`
- `the_verge`

3. `URL/domain sumber`
- `https://www.theverge.com/`

4. `Fokus media`
- Perangkat, aplikasi, platform digital, AI, kebijakan teknologi.

5. `Discovery artikel`
- RSS/Atom tersedia: `Ya`, Atom valid di `https://www.theverge.com/rss/index.xml`
- News sitemap tersedia: `Ya`, `https://www.theverge.com/sitemaps/google_news`
- XML sitemap tersedia: `Ya`, sitemap index besar dan usable
- Metode discovery utama yang dipakai: feed Atom dan `google_news`, dengan sitemap index sebagai jalur arsip/pemetaan

6. `Kemampuan ekstraksi field`
- Canonical URL tersedia: `Ya`
- `title` diambil dari mana: tag `<title>`, `og:title`, `twitter:title`, dan JSON-LD
- `published_at` diambil dari mana: meta `article:published_time`, dengan cross-check JSON-LD
- `thumbnail_url` diambil dari mana: `og:image`
- `content_text` diambil dari mana: `NewsArticle.articleBody` di JSON-LD
- JSON-LD tersedia atau tidak: `Ya`, `NewsArticle` konsisten
- Open Graph tersedia atau tidak: `Ya`
- Konten tersedia di HTML awal atau tidak: `Ya`
- Perlu JavaScript atau tidak: `Tidak`

7. `Batasan sumber`
- Robots mengizinkan atau tidak: `Ya`
- Login diperlukan atau tidak: `Tidak terlihat diperlukan`
- Paywall ada atau tidak: `Tidak terlihat pada audit ini`
- Label sponsor bisa dikenali atau tidak: `Belum diverifikasi khusus`
- Catatan struktur khusus bila ada: sumber konten paling stabil bukan paragraf HTML biasa, melainkan `articleBody` pada JSON-LD

8. `Hasil audit`
- Jumlah sampel dicek: `10` artikel dari feed dan `18` artikel dari news sitemap
- Keberhasilan ekstraksi field penting: stabil untuk canonical URL, title, twitter title, meta description, published time, JSON-LD, og:image, dan content text
- Masalah yang ditemukan: tidak ada masalah besar pada field inti
- Status akhir audit: `usable`

## Ars Technica

1. `Nama media`
- `Ars Technica`

2. `source_id`
- `ars_technica`

3. `URL/domain sumber`
- `https://arstechnica.com/`

4. `Fokus media`
- Software, hardware, infrastruktur IT, sains, kebijakan teknologi.

5. `Discovery artikel`
- RSS/Atom tersedia: `Ya`, feed usable
- News sitemap tersedia: `Tidak terbukti usable`
- XML sitemap tersedia: `Tidak terbukti usable`
- Metode discovery utama yang dipakai: feed RSS, karena sitemap publik tidak terbukti usable

6. `Kemampuan ekstraksi field`
- Canonical URL tersedia: `Belum bisa diverifikasi`
- `title` diambil dari mana: `Belum bisa diverifikasi`
- `published_at` diambil dari mana: `Belum bisa diverifikasi`
- `thumbnail_url` diambil dari mana: `Belum bisa diverifikasi`
- `content_text` diambil dari mana: `Belum bisa diverifikasi`
- JSON-LD tersedia atau tidak: `Belum bisa diverifikasi`
- Open Graph tersedia atau tidak: `Belum bisa diverifikasi`
- Konten tersedia di HTML awal atau tidak: `Belum bisa diverifikasi`
- Perlu JavaScript atau tidak: `Tidak bisa disimpulkan`, karena halaman artikel diblok challenge

7. `Batasan sumber`
- Robots mengizinkan atau tidak: `Robots tidak mengumumkan sitemap, tetapi hambatan utama bukan robots`
- Login diperlukan atau tidak: `Tidak terlihat diperlukan`
- Paywall ada atau tidak: `Tidak terlihat pada audit ini`
- Label sponsor bisa dikenali atau tidak: `Belum diverifikasi`
- Catatan struktur khusus bila ada: halaman artikel mengembalikan `202` dengan `AWS WAF challenge` dan body kosong untuk request script biasa

8. `Hasil audit`
- Jumlah sampel dicek: `10` artikel dari feed
- Keberhasilan ekstraksi field penting: `0/10`, tetapi ini disebabkan challenge, bukan bukti field tidak ada
- Masalah yang ditemukan: article page diblok oleh `AWS WAF challenge`
- Status akhir audit: `feed usable, article page extraction belum usable`

## BleepingComputer

1. `Nama media`
- `BleepingComputer`

2. `source_id`
- `bleepingcomputer`

3. `URL/domain sumber`
- `https://www.bleepingcomputer.com/`

4. `Fokus media`
- Keamanan siber, malware, kerentanan, kebocoran data.

5. `Discovery artikel`
- RSS/Atom tersedia: `Ya`, feed usable
- News sitemap tersedia: `Ya`, child sitemap berita `news1.txt.gz`
- XML sitemap tersedia: `Ya`, `sitemap_index.xml.gz`
- Metode discovery utama yang dipakai: feed RSS, dengan cross-check dari child sitemap berita

6. `Kemampuan ekstraksi field`
- Canonical URL tersedia: `Ya`
- `title` diambil dari mana: tag `<title>`, `og:title`, `twitter:title`
- `published_at` diambil dari mana: jangan mengandalkan meta `article:published_time`; perlu fallback ke sumber lain
- `thumbnail_url` diambil dari mana: `og:image`
- `content_text` diambil dari mana: paragraf artikel di initial HTML
- JSON-LD tersedia atau tidak: `Ya`, tetapi `NewsArticle` tidak selalu konsisten
- Open Graph tersedia atau tidak: `Ya`
- Konten tersedia di HTML awal atau tidak: `Ya`
- Perlu JavaScript atau tidak: `Tidak`

7. `Batasan sumber`
- Robots mengizinkan atau tidak: `Ya`, sitemap diumumkan
- Login diperlukan atau tidak: `Tidak untuk artikel news`; jalur forum login memang ada di robots
- Paywall ada atau tidak: `Tidak terlihat pada audit ini`
- Label sponsor bisa dikenali atau tidak: `Belum diverifikasi khusus`
- Catatan struktur khusus bila ada: `published_at_meta` tidak tersedia pada seluruh sampel; JSON-LD selalu ada tetapi tidak selalu bertipe `NewsArticle`

8. `Hasil audit`
- Jumlah sampel dicek: `10` artikel dari feed, `20` artikel dari child sitemap berita
- Keberhasilan ekstraksi field penting: kuat untuk canonical URL, title, twitter title, meta description, og:image, dan content text
- Masalah yang ditemukan: `published_at_meta` tidak tersedia; `NewsArticle` JSON-LD tidak 100 persen konsisten
- Status akhir audit: `usable`

## InfoQ

1. `Nama media`
- `InfoQ`

2. `source_id`
- `infoq`

3. `URL/domain sumber`
- `https://www.infoq.com/`

4. `Fokus media`
- Software engineering, arsitektur, cloud, DevOps, data, machine learning.

5. `Discovery artikel`
- RSS/Atom tersedia: `Tidak berhasil diambil oleh request script biasa`
- News sitemap tersedia: `Tidak berhasil diambil oleh request script biasa`
- XML sitemap tersedia: `Dideklarasikan secara manual`, tetapi tidak berhasil diambil oleh request script biasa
- Metode discovery utama yang dipakai: belum ada jalur discovery otomatis yang usable untuk Python biasa

6. `Kemampuan ekstraksi field`
- Canonical URL tersedia: `Belum bisa diverifikasi`
- `title` diambil dari mana: `Belum bisa diverifikasi`
- `published_at` diambil dari mana: `Belum bisa diverifikasi`
- `thumbnail_url` diambil dari mana: `Belum bisa diverifikasi`
- `content_text` diambil dari mana: `Belum bisa diverifikasi`
- JSON-LD tersedia atau tidak: `Belum bisa diverifikasi`
- Open Graph tersedia atau tidak: `Belum bisa diverifikasi`
- Konten tersedia di HTML awal atau tidak: `Belum bisa diverifikasi`
- Perlu JavaScript atau tidak: `Tidak bisa disimpulkan`, karena discovery dan article page sama-sama diblok

7. `Batasan sumber`
- Robots mengizinkan atau tidak: `Secara manual robots valid`, tetapi automation biasa tetap diblok lapisan verifikasi
- Login diperlukan atau tidak: `Tidak terlihat diperlukan`
- Paywall ada atau tidak: `Tidak terlihat pada audit ini`
- Label sponsor bisa dikenali atau tidak: `Belum diverifikasi`
- Catatan struktur khusus bila ada: hampir semua jalur request otomatis memberi `405` dan halaman `Human Verification`

8. `Hasil audit`
- Jumlah sampel dicek: tidak ada batch artikel valid yang bisa diaudit
- Keberhasilan ekstraksi field penting: belum bisa diuji secara valid
- Masalah yang ditemukan: discovery, sitemap, homepage, dan content listing diblok `Human Verification`
- Status akhir audit: `partially declared, but not usable for normal Python automation`

## VentureBeat

1. `Nama media`
- `VentureBeat`

2. `source_id`
- `venturebeat`

3. `URL/domain sumber`
- `https://venturebeat.com/`

4. `Fokus media`
- AI, data, cloud, cybersecurity, enterprise technology.

5. `Discovery artikel`
- RSS/Atom tersedia: `Ya`, feed valid di `https://venturebeat.com/feed`
- News sitemap tersedia: `Dideklarasikan`, tetapi tidak usable karena diblok checkpoint
- XML sitemap tersedia: `Dideklarasikan`, tetapi tidak usable karena diblok checkpoint
- Metode discovery utama yang dipakai: feed RSS, karena sitemap tidak bisa dipakai otomatis

6. `Kemampuan ekstraksi field`
- Canonical URL tersedia: `Belum bisa diverifikasi`
- `title` diambil dari mana: `Belum bisa diverifikasi`
- `published_at` diambil dari mana: `Belum bisa diverifikasi`
- `thumbnail_url` diambil dari mana: `Belum bisa diverifikasi`
- `content_text` diambil dari mana: `Belum bisa diverifikasi`
- JSON-LD tersedia atau tidak: `Belum bisa diverifikasi`
- Open Graph tersedia atau tidak: `Belum bisa diverifikasi`
- Konten tersedia di HTML awal atau tidak: `Belum bisa diverifikasi`
- Perlu JavaScript atau tidak: `Tidak bisa disimpulkan`, karena article page diblok checkpoint

7. `Batasan sumber`
- Robots mengizinkan atau tidak: `Ya`, robots valid dan mendeklarasikan dua sitemap resmi
- Login diperlukan atau tidak: `Tidak terlihat diperlukan`
- Paywall ada atau tidak: `Tidak terlihat pada audit ini`
- Label sponsor bisa dikenali atau tidak: `Ya, secara jalur`, karena `robots.txt` memuat `/sponsored-posts`
- Catatan struktur khusus bila ada: homepage, sitemap, dan article page terkena `Vercel Security Checkpoint`

8. `Hasil audit`
- Jumlah sampel dicek: `7` artikel dari feed
- Keberhasilan ekstraksi field penting: tidak berhasil karena semua article request diblok checkpoint
- Masalah yang ditemukan: `429` dan halaman `Vercel Security Checkpoint` pada article page
- Status akhir audit: `feed usable, article fetch blocked`

## DailySocial

1. `Nama media`
- `DailySocial`

2. `source_id`
- `dailysocial`

3. `URL/domain sumber`
- `https://news.dailysocial.id/`

4. `Fokus media`
- Startup Indonesia, pendanaan, inovasi, transformasi digital.

5. `Discovery artikel`
- RSS/Atom tersedia: `Ya, parsial`; feed umum tidak usable, tetapi feed kategori `tech-business` valid
- News sitemap tersedia: `Tidak ditemukan sebagai jalur khusus`
- XML sitemap tersedia: `Ya`, root `sitemap_index.xml` dengan banyak child sitemap
- Metode discovery utama yang dipakai: feed kategori `https://news.dailysocial.id/post/category/tech-business/feed/`

6. `Kemampuan ekstraksi field`
- Canonical URL tersedia: `Ya`
- `title` diambil dari mana: tag `<title>` dan `og:title`
- `published_at` diambil dari mana: meta `article:published_time`, dengan cross-check JSON-LD
- `thumbnail_url` diambil dari mana: `og:image`
- `content_text` diambil dari mana: paragraf artikel di initial HTML
- JSON-LD tersedia atau tidak: `Ya`, `NewsArticle` konsisten
- Open Graph tersedia atau tidak: `Ya`
- Konten tersedia di HTML awal atau tidak: `Ya`
- Perlu JavaScript atau tidak: `Tidak`

7. `Batasan sumber`
- Robots mengizinkan atau tidak: `Ya`, root sitemap diumumkan
- Login diperlukan atau tidak: `Tidak terlihat diperlukan`
- Paywall ada atau tidak: `Tidak terlihat pada audit ini`
- Label sponsor bisa dikenali atau tidak: `Belum diverifikasi khusus`
- Catatan struktur khusus bila ada: feed umum homepage mengarah kembali ke homepage; discovery paling relevan justru feed kategori `tech-business`

8. `Hasil audit`
- Jumlah sampel dicek: `20` artikel dari feed kategori `tech-business`
- Keberhasilan ekstraksi field penting: stabil untuk canonical URL, title, published time, JSON-LD, dan content text; `twitter_title` tidak tersedia; `meta_description` tidak tersedia; `og:image` tersedia `18/20`
- Masalah yang ditemukan: feed umum tidak usable; beberapa halaman tidak punya `og:image`; `meta_description` dan `twitter_title` tidak layak diandalkan
- Status akhir audit: `usable`

## CNBC Indonesia Tech

1. `Nama media`
- `CNBC Indonesia Tech`

2. `source_id`
- `cnbc_indonesia_tech`

3. `URL/domain sumber`
- `https://www.cnbcindonesia.com/`

4. `Fokus media`
- Startup, fintech, bisnis teknologi, ekonomi digital Indonesia.

5. `Discovery artikel`
- RSS/Atom tersedia: `Ya`, feed Tech valid di `https://www.cnbcindonesia.com/tech/rss`
- News sitemap tersedia: `Ya`, `https://www.cnbcindonesia.com/tech/sitemap_news.xml`
- XML sitemap tersedia: `Ya`, root sitemap valid dan usable
- Metode discovery utama yang dipakai: feed Tech, dengan cross-check ke sitemap Tech

6. `Kemampuan ekstraksi field`
- Canonical URL tersedia: `Ya`
- `title` diambil dari mana: tag `<title>`, `og:title`, dan JSON-LD
- `published_at` diambil dari mana: JSON-LD
- `thumbnail_url` diambil dari mana: `og:image`
- `content_text` diambil dari mana: paragraf artikel di initial HTML
- JSON-LD tersedia atau tidak: `Ya`, `NewsArticle` konsisten
- Open Graph tersedia atau tidak: `Ya`
- Konten tersedia di HTML awal atau tidak: `Ya`
- Perlu JavaScript atau tidak: `Tidak`

7. `Batasan sumber`
- Robots mengizinkan atau tidak: `Ya`, root sitemap diumumkan di `robots.txt`
- Login diperlukan atau tidak: `Tidak terlihat diperlukan`
- Paywall ada atau tidak: `Tidak terlihat pada audit ini`
- Label sponsor bisa dikenali atau tidak: `Belum diverifikasi khusus`
- Catatan struktur khusus bila ada: `twitter:title` tidak muncul; `published_at` lebih aman diambil dari JSON-LD daripada meta `article:published_time`

8. `Hasil audit`
- Jumlah sampel dicek: `20` artikel dari feed Tech
- Keberhasilan ekstraksi field penting: stabil untuk canonical URL, title, meta description, JSON-LD, og:image, dan content text
- Masalah yang ditemukan: `twitter:title` tidak tersedia; `article:published_time` tidak tersedia
- Status akhir audit: `usable`

## ANTARA Tekno

1. `Nama media`
- `ANTARA Tekno`

2. `source_id`
- `antara_tekno`

3. `URL/domain sumber`
- `https://www.antaranews.com/`

4. `Fokus media`
- Teknologi Indonesia, perangkat, platform digital, kebijakan pemerintah.

5. `Discovery artikel`
- RSS/Atom tersedia: `Ya`, feed relevan `https://www.antaranews.com/rss/tekno.xml`
- News sitemap tersedia: `Tidak ditemukan`
- XML sitemap tersedia: `Tidak ditemukan usable`
- Metode discovery utama yang dipakai: feed `tekno.xml`

6. `Kemampuan ekstraksi field`
- Canonical URL tersedia: `Ya`
- `title` diambil dari mana: tag `<title>`, `og:title`, `twitter:title`, dan JSON-LD
- `published_at` diambil dari mana: meta `article:published_time`, dengan cross-check JSON-LD
- `thumbnail_url` diambil dari mana: `og:image`
- `content_text` diambil dari mana: paragraf artikel di initial HTML
- JSON-LD tersedia atau tidak: `Ya`, `NewsArticle` konsisten
- Open Graph tersedia atau tidak: `Ya`
- Konten tersedia di HTML awal atau tidak: `Ya`
- Perlu JavaScript atau tidak: `Tidak`

7. `Batasan sumber`
- Robots mengizinkan atau tidak: `Ya`, tetapi tidak memberi sitemap
- Login diperlukan atau tidak: `Tidak terlihat diperlukan`
- Paywall ada atau tidak: `Tidak terlihat pada audit ini`
- Label sponsor bisa dikenali atau tidak: `Belum diverifikasi khusus`
- Catatan struktur khusus bila ada: discovery artikel bergantung pada feed kanal karena sitemap publik usable tidak ditemukan

8. `Hasil audit`
- Jumlah sampel dicek: `20` artikel dari feed `tekno.xml`
- Keberhasilan ekstraksi field penting: sangat stabil untuk canonical URL, title, twitter title, meta description, published time, JSON-LD, og:image, dan content text
- Masalah yang ditemukan: tidak ada masalah besar pada field inti
- Status akhir audit: `usable`
