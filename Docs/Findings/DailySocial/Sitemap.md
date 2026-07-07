# DailySocial - Sitemap

## Sumber

- Root sitemap yang diumumkan di `robots.txt`: `https://news.dailysocial.id/sitemap_index.xml`

## Ringkasan Root Sitemap

- Status root sitemap: `200`
- Bentuk root sitemap: `sitemapindex`
- Jumlah child sitemap: `64`
- Semua child sitemap yang diaudit berhasil diakses.
- Semua child sitemap bertipe `urlset`, tidak ada child bertipe `sitemapindex`.

## Jenis Child Sitemap yang Ditemukan

- `post-sitemap.xml` sampai seri `post-sitemap` lainnya: arsip URL artikel/post.
- `page-sitemap.xml`: URL halaman statis/non-post.
- `category-sitemap.xml`: URL halaman kategori.
- `post_tag-sitemap.xml` sampai `post_tag-sitemap7.xml`: URL halaman tag.
- `author-sitemap.xml`: URL halaman author.

## Temuan Penting

- `post-sitemap.xml` adalah child sitemap paling mutakhir yang terlihat dari root sitemap.
- `post-sitemap.xml` berisi `1001` URL.
- Sample awal `post-sitemap.xml` menunjukkan ia mencampur homepage dan artikel lama, jadi tidak ideal dipakai sendirian sebagai sumber artikel terbaru tanpa filter tambahan.
- `category-sitemap.xml` berisi `41` URL kategori.
- Dari audit homepage dan feed, jalur yang paling relevan untuk fokus Orviko Signal saat ini adalah kategori `tech-business`.
- Feed kategori `tech-business` terbukti aktif dan berisi artikel terbaru sampai `Fri, 03 Jul 2026 06:47:00 +0000`.
- Feed kategori `entrepreneur` memang ada, tetapi sampel terbaru yang terlihat justru berhenti di `Fri, 03 May 2024 06:15:11 +0000`, jadi kurang cocok sebagai jalur utama untuk artikel terkini.

## Implikasi untuk Discovery

- Root sitemap DailySocial berguna untuk memetakan struktur sumber secara menyeluruh.
- Untuk discovery artikel yang paling relevan dan segar, feed kategori `tech-business` lebih praktis daripada menarik langsung dari seluruh `post-sitemap` yang sangat besar.
- Sitemap kategori tetap berguna sebagai referensi struktur taxonomy DailySocial, terutama untuk memahami area konten seperti `tech-business` dan kategori turunannya.

## Referensi File Audit

- Detail root dan semua child sitemap tersimpan di:
  - `Docs/Findings/DailySocial/Sitemap-Index.md`
  - `Docs/Findings/DailySocial/Sitemap-Index.json`
