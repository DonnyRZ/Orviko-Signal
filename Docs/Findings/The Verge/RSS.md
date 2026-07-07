# The Verge - RSS

## Sumber

- Homepage: `https://www.theverge.com/`
- Kandidat feed: `https://www.theverge.com/rss/index.xml`
- Kandidat feed: `https://www.theverge.com/rss/index.rss`
- Kandidat feed: `https://www.theverge.com/rss`
- Kandidat feed: `https://www.theverge.com/atom.xml`

## Deklarasi Feed dari Homepage

- rel=alternate | type=`application/rss+xml` | href=`/rss/index.xml` | title=`The Verge`

## Hasil Pemeriksaan Kandidat Feed

- `https://www.theverge.com/rss/index.xml` -> type `atom`, visible entries `10`
- `https://www.theverge.com/rss/index.rss` -> `error`
- `https://www.theverge.com/rss` -> `error`
- `https://www.theverge.com/atom.xml` -> type `atom`, visible entries `10`

## Detail Feed yang Berhasil Dibaca

### `https://www.theverge.com/rss/index.xml`

- Tipe: `atom`
- Root tag: `{http://www.w3.org/2005/Atom}feed`
- Jumlah entry yang terlihat saat audit: `10`

Contoh entry:
- `NASA launched an emergency mission to stop the Swift Observatory from crashing to Earth`
  - URL: `https://www.theverge.com/science/961459/nasa-emergency-save-swift-observatory-katalyst-space-technologies`
  - Waktu: `2026-07-04T15:06:27-04:00`
- `White House deletes thousands of web pages about energy conservation as heatwave slams US`
  - URL: `https://www.theverge.com/policy/961449/white-house-mamdani-heatwave-deletion`
  - Waktu: `2026-07-04T13:15:24-04:00`
- `Matic’s robot vacuum is getting a $250 price hike in September`
  - URL: `https://www.theverge.com/gadgets/960753/matic-robot-vacuum-mop-price-increase-cost-buy`
  - Waktu: `2026-07-02T15:53:56-04:00`
- `Flatbush Zombies’ Erick the Architect misses his BlackBerry keyboard`
  - URL: `https://www.theverge.com/entertainment/960958/flatbush-zombies-erick-the-architect-interview`
  - Waktu: `2026-07-02T15:41:08-04:00`
- `Hey number pad lovers, this is a keyboard we can finally agree on`
  - URL: `https://www.theverge.com/tech/960837/epomaker-rt98-mechanical-keyboard-modular-numpad-review`
  - Waktu: `2026-07-02T22:10:29-04:00`

### `https://www.theverge.com/atom.xml`

- Tipe: `atom`
- Root tag: `{http://www.w3.org/2005/Atom}feed`
- Jumlah entry yang terlihat saat audit: `10`

Contoh entry:
- `NASA launched an emergency mission to stop the Swift Observatory from crashing to Earth`
  - URL: `https://www.theverge.com/science/961459/nasa-emergency-save-swift-observatory-katalyst-space-technologies`
  - Waktu: `2026-07-04T15:06:27-04:00`
- `White House deletes thousands of web pages about energy conservation as heatwave slams US`
  - URL: `https://www.theverge.com/policy/961449/white-house-mamdani-heatwave-deletion`
  - Waktu: `2026-07-04T13:15:24-04:00`
- `Matic’s robot vacuum is getting a $250 price hike in September`
  - URL: `https://www.theverge.com/gadgets/960753/matic-robot-vacuum-mop-price-increase-cost-buy`
  - Waktu: `2026-07-02T15:53:56-04:00`
- `Flatbush Zombies’ Erick the Architect misses his BlackBerry keyboard`
  - URL: `https://www.theverge.com/entertainment/960958/flatbush-zombies-erick-the-architect-interview`
  - Waktu: `2026-07-02T15:41:08-04:00`
- `Hey number pad lovers, this is a keyboard we can finally agree on`
  - URL: `https://www.theverge.com/tech/960837/epomaker-rt98-mechanical-keyboard-modular-numpad-review`
  - Waktu: `2026-07-02T22:10:29-04:00`

## Kesimpulan Awal

- Dokumen ini baru mencatat keberadaan dan bentuk feed discovery The Verge.
- Penentuan apakah RSS atau Atom layak jadi discovery utama akan diputuskan setelah news sitemap dan sitemap indeks selesai diperiksa.
