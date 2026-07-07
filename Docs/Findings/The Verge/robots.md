# The Verge - Robots

## Sumber

- `https://www.theverge.com/robots.txt`

## Hasil Pemeriksaan

- `robots.txt` tersedia dan dapat diakses.
- Jumlah grup user-agent yang terlihat: `106`
- Jumlah sitemap yang diumumkan: `2`

## Aturan untuk `User-agent: *`

- Jumlah blok wildcard yang terlihat: `2`

### Blok Wildcard 1

Allow:
- `/wp-admin/admin-ajax.php`
Disallow:
- `/wp-admin/`

### Blok Wildcard 2

Allow:
- `/sp/`
Disallow:
- `/admin`
- `/newfanshot`
- `/users/*/replies`
- `/users/*/comments`
- `/login`
- `/account`
- `/auth/*`
- `/chorus_auth`
- `/sso`
- `/search`
- `/the-highlight$`
- `/share$`
- `/share/*`
- `/share?*`

## Sitemap yang Diumumkan

- `https://www.theverge.com/sitemaps/google_news`
- `https://www.theverge.com/sitemaps`

## Kesimpulan Awal

- Dokumen ini baru mencatat aturan `robots.txt` sebagai dasar discovery.
- The Verge memiliki aturan `robots` yang lebih kompleks daripada TechCrunch karena ada banyak blok bot khusus dan lebih dari satu blok wildcard.
- Keputusan final tentang jalur discovery The Verge akan ditentukan setelah RSS/Atom, news sitemap, dan sitemap indeks selesai diperiksa.

## Catatan Raw

- Raw `robots.txt` juga disimpan dalam file JSON hasil script untuk referensi audit.
