# Ars Technica - RSS

## Sumber

- Homepage: `https://arstechnica.com/`

## Hasil Pemeriksaan Homepage

- Canonical homepage tidak terdeteksi saat audit.
- Status HTTP homepage: `202`
- Final URL homepage: `https://arstechnica.com/`
- Content-Type homepage: `text/html; charset=UTF-8`
- Ukuran body homepage: `0` byte
- Tidak ditemukan deklarasi feed yang jelas di tag `<link rel="alternate">` homepage.

## Hasil Pemeriksaan Endpoint Kandidat

### `https://feeds.arstechnica.com/arstechnica/index`

- Status HTTP: `200`
- Final URL: `https://feeds.arstechnica.com/arstechnica/index`
- Content-Type: `text/xml; charset=utf-8`
- Root tag: `rss`
- Jumlah item yang terlihat: `20`
- Contoh judul:
  - `Chemical accidents rise as Trump administration proposes weakening safety rules`
  - `The missing 500 million: Cosmic bombardment melted Earth's first crust`
  - `Review: Supergirl is not the disaster its low box office suggests`
  - `When the ability to smell goes away`
  - `A martian rock has lots of carbon on it, and it's not clear why`

### `https://arstechnica.com/feed/`

- Status HTTP: `200`
- Final URL: `https://arstechnica.com/feed/`
- Content-Type: `application/rss+xml; charset=UTF-8`
- Root tag: `rss`
- Jumlah item yang terlihat: `20`
- Contoh judul:
  - `Chemical accidents rise as Trump administration proposes weakening safety rules`
  - `The missing 500 million: Cosmic bombardment melted Earth's first crust`
  - `Review: Supergirl is not the disaster its low box office suggests`
  - `When the ability to smell goes away`
  - `A martian rock has lots of carbon on it, and it's not clear why`

### `https://arstechnica.com/rss/`

- Status: `error`
- Error: `no element found: line 1, column 0`

### `https://arstechnica.com/feed`

- Status HTTP: `200`
- Final URL: `https://arstechnica.com/feed/`
- Content-Type: `application/rss+xml; charset=UTF-8`
- Root tag: `rss`
- Jumlah item yang terlihat: `20`
- Contoh judul:
  - `Chemical accidents rise as Trump administration proposes weakening safety rules`
  - `The missing 500 million: Cosmic bombardment melted Earth's first crust`
  - `Review: Supergirl is not the disaster its low box office suggests`
  - `When the ability to smell goes away`
  - `A martian rock has lots of carbon on it, and it's not clear why`

## Kesimpulan Awal

- Dokumen ini baru memeriksa apakah Ars Technica memiliki feed discovery yang bisa dipakai.
- Hasil homepage harus dibaca hati-hati jika response homepage tidak benar-benar memberikan HTML normal.
- Keputusan final tentang feed utama akan ditentukan dari endpoint yang benar-benar hidup dan konsisten.
