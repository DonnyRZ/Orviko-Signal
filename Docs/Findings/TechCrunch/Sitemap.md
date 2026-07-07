# TechCrunch - Sitemap

## Sumber

- `https://techcrunch.com/news-sitemap.xml`
- `https://techcrunch.com/sitemap.xml`
- `https://techcrunch.com/sitemap-page-1.xml`
- `https://techcrunch.com/sitemap-page-2.xml`
- `https://techcrunch.com/sitemap-page-3.xml`
- `https://techcrunch.com/sitemap-page-4.xml`
- Hasil audit lanjutan:
  - `Docs/Findings/TechCrunch/Sitemap-Index.md`
  - `Docs/Findings/TechCrunch/Sitemap-Index.json`
  - `Docs/Findings/TechCrunch/Sitemap-Index.csv`

## Ruang Lingkup Temuan

Dokumen ini membahas dua hal berbeda:

- `news-sitemap.xml` sebagai sitemap berita
- `sitemap.xml` sebagai sitemap indeks

Keduanya sama-sama bisa dipakai untuk discovery, tetapi fungsinya tidak sama.

## 1. News Sitemap

### URL

- `https://techcrunch.com/news-sitemap.xml`

### Status

- Dapat diakses
- Berformat XML sitemap berita
- Bukan sitemap indeks
- Isinya langsung daftar URL artikel/news

### Field yang Terlihat per Entry

Field yang terlihat saat pemeriksaan:

- `loc`
- `news:publication`
- `news:name`
- `news:language`
- `news:publication_date`
- `news:title`

### Karakter Data

- Fokus pada artikel/news yang relatif baru
- Struktur jauh lebih rapi untuk kebutuhan discovery berita dibanding `sitemap.xml`
- Setiap item langsung memberi:
  - URL artikel
  - nama publikasi
  - bahasa
  - waktu publikasi
  - judul

### Contoh Bentuk Data

Struktur item yang terlihat mengikuti pola seperti ini:

```xml
<url>
  <loc>https://techcrunch.com/2026/07/04/new-google-commercial-imagines-a-declaration-of-independence-written-with-help-from-ai/</loc>
  <news:news>
    <news:publication>
      <news:name>TechCrunch</news:name>
      <news:language>en</news:language>
    </news:publication>
    <news:publication_date>2026-07-04T20:55:25+00:00</news:publication_date>
    <news:title>New Google commercial imagines a Declaration of Independence written with help from AI</news:title>
  </news:news>
</url>
```

### Jumlah Entry yang Terlihat Saat Pemeriksaan

- Dari hasil pemeriksaan yang dilakukan saat itu, terlihat `9 URL`

Catatan:

- Angka ini adalah jumlah item yang terlihat pada hasil fetch saat pemeriksaan
- Dokumen ini tidak menyimpulkan bahwa kapasitas news sitemap TechCrunch selalu hanya `9`

### Hubungan dengan RSS

- Ada overlap dengan item yang muncul di RSS
- Contoh item terbaru yang terlihat di `news-sitemap.xml` juga muncul di `RSS`
- Artinya:
  - `RSS` dan `news-sitemap` sama-sama bisa dipakai untuk menemukan artikel baru
  - tetapi `news-sitemap` memberi struktur berita yang lebih eksplisit

### Item Terbaru yang Terlihat Saat Dicek

- Judul:
  - `New Google commercial imagines a Declaration of Independence written with help from AI`
- URL:
  - `https://techcrunch.com/2026/07/04/new-google-commercial-imagines-a-declaration-of-independence-written-with-help-from-ai/`
- Waktu publikasi:
  - `2026-07-04T20:55:25+00:00`
- Konversi `Asia/Jakarta`:
  - `05 Juli 2026 03:55:25 WIB`

### Nilai untuk Orviko

- Cocok untuk discovery artikel news
- Sudah menyediakan field penting awal:
  - `article_url`
  - `title`
  - `published_at`
  - `source name`
- Tidak menyediakan `content_text` penuh
- Tetap perlu kunjungan ke halaman artikel untuk ekstraksi konten utama

## 2. Sitemap Indeks

### URL

- `https://techcrunch.com/sitemap.xml`

### Status

- Dapat diakses
- Berformat `sitemapindex`
- Tidak berisi artikel langsung
- Berisi daftar file sitemap turunan

### Field yang Terlihat per Entry

Pada level indeks, field yang terlihat adalah:

- `loc`
- `lastmod`

### Fungsi Nyata `sitemap.xml`

Setelah dicek langsung, fungsi `sitemap.xml` TechCrunch adalah:

- menjadi pintu masuk ke banyak sitemap turunan
- mengelompokkan URL TechCrunch ke dalam banyak tipe halaman
- membantu discovery seluruh lanskap URL TechCrunch, bukan hanya artikel news reguler

Jadi `sitemap.xml` bukan feed artikel utama, melainkan peta induk sitemap.

## 3. Hasil Audit Sitemap Turunan dari `sitemap.xml`

### Pemeriksaan Awal Manual

Pemeriksaan manual pada page awal menunjukkan:

- `sitemap-page-1.xml` berisi campuran:
  - `video`
  - `newsletters`
  - `press-release`
  - homepage
- `sitemap-page-2.xml` sampai `sitemap-page-4.xml` berisi `video` saja

Contoh URL nyata yang ditemukan:

- `https://techcrunch.com/video/why-everyone-from-openai-to-spacex-is-building-their-own-chips-and-turning-up-the-heat-on-nvidia/`
- `https://techcrunch.com/newsletters/strictlyvc/`
- `https://techcrunch.com/press-release/trendos-launches-ad-radar-to-reveal-which-brands-are-advertising-inside-chatgpt/`

Temuan awal ini sudah menunjukkan bahwa sitemap turunan TechCrunch tidak berfokus hanya pada artikel news.

### Audit Lanjutan dengan Script

Dilakukan audit lanjutan menggunakan script:

- `Script/analyze_techcrunch_sitemap_pages.py`

Output audit tersimpan di:

- `Docs/Findings/TechCrunch/Sitemap-Index.md`
- `Docs/Findings/TechCrunch/Sitemap-Index.json`
- `Docs/Findings/TechCrunch/Sitemap-Index.csv`

Range yang sudah diaudit:

- `sitemap-page-30.xml` sampai `sitemap-page-2055.xml`

### Pola Nyata yang Ditemukan

Pola isi sitemap turunan berubah sesuai rentang page. Temuan utamanya:

- `30-71` dominan `video`
- `72` campuran `video` dan `events`
- `73-74` bergeser ke `events`
- `75-80` bergeser ke `sponsor`
- `81-89` bergeser ke `podcast`
- `90-98` ada `startup-battlefield`
- `99-124` dominan `author`
- `125` ke atas mulai banyak URL berbasis tahun
  - `2026`
  - `2025`
  - `2024`
  - `2023`
  - `2022`
  - `2021`
  - `2020`
  - `2019`
  - `2018`
  - `2017`
  - `2016`
  - `2015`
  - `2014`
  - `2013`
  - `2012`
  - `2011`
  - `2010`
  - `2009`
  - `2008`
  - `2007`
  - `2006`
  - `2005`
- `1430-1433` berisi campuran banyak tipe halaman non-artikel
- `1434-2055` dominan `tag`

### Contoh Pergeseran Pola

Beberapa titik perubahan penting yang teramati:

- page `30`:
  - `video:200`
- page `73`:
  - `events:200`
- page `75`:
  - `sponsor:200`
- page `81`:
  - `podcast:200`
- page `90`:
  - `startup-battlefield:200`
- page `99`:
  - `author:200`
- page `125`:
  - `2026:200`
- page `176`:
  - `2024:200`
- page `269`:
  - `2022:200`
- page `330`:
  - `2021:200`
- page `387`:
  - `2020:200`
- page `444`:
  - `2019:200`
- page `501`:
  - `2018:200`
- page `625`:
  - `2016:200`
- page `750`:
  - `2014:200`
- page `887`:
  - `2012:200`
- page `1050`:
  - `2010:200`
- page `1246`:
  - `2008:200`
- page `1406`:
  - `2006:200`
- page `1428`:
  - `2005:200`
- page `1434`:
  - `tag:200`
- page `2055`:
  - `tag:4`

### Anomali

- `page 962` menghasilkan `ParseError`
- Ini menunjukkan setidaknya ada satu sitemap turunan yang tidak bersih untuk diparse dalam audit tersebut
- Temuan ini penting bila nanti `sitemap.xml` ingin dipakai sebagai sumber discovery sekunder

## 4. Implikasi untuk Discovery Artikel Orviko

### News Sitemap

- Sangat relevan untuk discovery artikel news
- Lebih sempit, lebih jelas, dan lebih dekat ke kebutuhan Orviko Signal

### Sitemap Indeks

- Berguna untuk memahami struktur URL TechCrunch secara luas
- Bisa dipakai sebagai discovery sekunder atau pelengkap
- Tidak efisien bila diperlakukan sebagai sumber utama artikel news
- Alasannya:
  - terlalu banyak tipe halaman non-artikel
  - banyak URL non-news
  - perlu filtering tambahan yang lebih berat

## 5. Kesimpulan

- `news-sitemap.xml` TechCrunch adalah sumber discovery berita yang jelas dan langsung
- `sitemap.xml` TechCrunch adalah sitemap indeks, bukan daftar artikel langsung
- Sitemap turunan dari `sitemap.xml` memuat banyak tipe URL, bukan hanya artikel news
- Karena itu:
  - `news-sitemap.xml` lebih cocok sebagai sumber discovery utama untuk artikel news
  - `sitemap.xml` lebih cocok sebagai sumber discovery pelengkap atau sumber pemetaan struktur URL
