# InfoQ - Sitemap

## Sumber

- `https://www.infoq.com/robots.txt`
- endpoint kandidat sitemap yang diuji:
  - `https://www.infoq.com/sitemap.xml`
  - `https://www.infoq.com/sitemap_index.xml`
  - `https://www.infoq.com/news-sitemap.xml`
  - `https://www.infoq.com/sitemap-index.xml`
  - `https://www.infoq.com/sitemaps.xml`
- hasil audit:
  - `Docs/Findings/InfoQ/Sitemap-Probe.md`
  - `Docs/Findings/InfoQ/Sitemap-Probe.json`
  - `Docs/Findings/InfoQ/Access-Profile.md`

## Ruang Lingkup Temuan

Dokumen ini membahas:

- apakah InfoQ mengumumkan sitemap lewat `robots.txt`
- apakah endpoint sitemap umum bisa diakses
- apakah ada sitemap publik yang usable untuk discovery

## 1. Hasil dari `robots.txt`

Ada dua fakta yang harus dibedakan:

- verifikasi manual menunjukkan `robots.txt` valid dan berisi:
  - `Sitemap: https://www.infoq.com/sitemap.xml`
- tetapi request script biasa ke endpoint `robots.txt` membalas:
  - status HTTP: `405`
  - content type: `text/html; charset=UTF-8`
  - body response berisi halaman `Human Verification`

Artinya:

- InfoQ memang mengumumkan sitemap
- tetapi akses otomatis ke endpoint tersebut dibatasi oleh lapisan verifikasi

## 2. Endpoint Sitemap Kandidat yang Dicek

Endpoint yang diuji:

- `https://www.infoq.com/sitemap.xml`
- `https://www.infoq.com/sitemap_index.xml`
- `https://www.infoq.com/news-sitemap.xml`
- `https://www.infoq.com/sitemap-index.xml`
- `https://www.infoq.com/sitemaps.xml`

## 3. Hasil Nyata dari Probe

Semua endpoint di atas memberi pola yang sama:

- status HTTP: `405`
- content type: `text/html; charset=UTF-8`
- body response: halaman `Human Verification`

Tidak ada satu pun endpoint yang mengembalikan:

- XML sitemap
- sitemap index
- daftar URL yang bisa dipakai langsung

## 4. Apakah Ada Sitemap Publik yang Bisa Dipakai?

Berdasarkan audit ini:

- deklarasi sitemap ada secara manual di `robots.txt`
- tetapi endpoint `https://www.infoq.com/sitemap.xml` belum bisa diambil oleh request script biasa
- belum ditemukan news sitemap publik yang bisa diverifikasi usable
- belum ditemukan sitemap index publik yang bisa diverifikasi usable
- audit profil akses juga menunjukkan bahwa beberapa variasi header browser-like tetap berujung ke halaman verifikasi

Kesimpulan yang tepat:

- bukan berarti sitemap InfoQ tidak ada
- tetapi sitemap InfoQ yang diumumkan belum bisa diverifikasi isinya melalui request script biasa karena diblok oleh lapisan verifikasi

## 5. Implikasi untuk Discovery Orviko

Dalam kondisi audit saat ini:

- discovery berbasis sitemap untuk InfoQ belum usable
- jalur sitemap tidak bisa dijadikan sumber data yang bisa diandalkan untuk fetch otomatis biasa

## 6. Kesimpulan

- request script biasa ke `robots.txt` InfoQ tidak memberi response robots normal
- verifikasi manual menunjukkan bahwa InfoQ memang mengumumkan:
  - `https://www.infoq.com/sitemap.xml`
- semua percobaan akses otomatis ke endpoint sitemap kandidat membalas `Human Verification`
- audit profil akses memperkuat bahwa masalahnya bukan sekadar user-agent kosong atau header yang terlalu sederhana
- sampai tahap audit ini, isi sitemap InfoQ belum bisa diverifikasi usable melalui request script biasa
- status InfoQ untuk fase sitemap adalah:
  - `sitemap declared, but automated access blocked by verification layer`
