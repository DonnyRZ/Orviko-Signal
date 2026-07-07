# InfoQ - Article Page

## Sumber

- `Docs/Findings/InfoQ/robots.md`
- `Docs/Findings/InfoQ/RSS.md`
- `Docs/Findings/InfoQ/Sitemap-Probe.md`
- `Docs/Findings/InfoQ/Content-Path-Probe.md`
- `Docs/Findings/InfoQ/Access-Profile.md`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- apakah halaman konten InfoQ bisa diakses oleh request script biasa
- apakah audit halaman artikel bisa dilakukan dari jalur discovery yang tersedia
- apakah kegagalan audit disebabkan field hilang atau akses yang diblok

## 1. Hasil Discovery yang Relevan

Pada InfoQ, beberapa jalur discovery dan konten diuji:

- `robots.txt`
- homepage
- kandidat feed
- kandidat sitemap
- halaman konten umum:
  - `/news/`
  - `/articles/`
  - `/podcasts/`
  - `/presentations/`

Catatan penting:

- verifikasi manual menunjukkan `robots.txt` valid dan mengumumkan `https://www.infoq.com/sitemap.xml`
- tetapi request script biasa tetap diblok saat mencoba mengambil jalur discovery dan konten

## 2. Hasil yang Konsisten

Semua jalur otomatis yang diuji memberi pola yang sama:

- status HTTP: `405`
- content type: `text/html; charset=UTF-8`
- body response: halaman `Human Verification`

Ini berarti request script biasa tidak menerima HTML konten InfoQ yang sesungguhnya.

## 3. Apakah Audit Halaman Artikel Bisa Dilakukan?

Pada tahap audit ini:

- tidak ada feed yang berhasil diambil
- sitemap diumumkan secara manual, tetapi tidak berhasil diambil lewat request script biasa
- halaman konten umum pun diblok oleh verifikasi

Akibatnya:

- tidak ada jalur discovery otomatis yang berhasil menghasilkan URL artikel yang bisa diaudit dengan metode normal
- audit field halaman artikel belum bisa dilakukan secara valid

## 4. Makna Temuan Ini

Kesimpulan yang tepat bukan:

- "halaman artikel InfoQ tidak punya metadata atau konten"

Melainkan:

- "halaman artikel InfoQ belum bisa diaudit karena lapisan verifikasi memblokir akses request script biasa bahkan pada jalur discovery dan content listing"

## 5. Implikasi untuk Orviko

Dalam konteks audit sumber data:

- InfoQ belum usable untuk workflow fetch biasa berbasis request sederhana
- audit profil akses menunjukkan bahwa beberapa profil request browser-like yang masih wajar untuk crawler Python juga tetap diblok
- sebelum artikel InfoQ bisa diaudit lebih jauh, akses verifikasi ini harus bisa dilewati dengan metode teknis lain

## 6. Kesimpulan

- audit halaman artikel InfoQ belum bisa dilakukan secara valid
- penyebab utamanya adalah `Human Verification` / WAF challenge yang konsisten muncul pada:
  - homepage
  - feed candidates
  - sitemap candidates
  - content listing paths
- `robots.txt` tetap penting karena verifikasi manual menunjukkan adanya deklarasi sitemap
- jadi status InfoQ saat ini adalah:
  - `article-page audit blocked by verification layer`
  - `overall source status: partially declared, but not usable for normal Python automation`
