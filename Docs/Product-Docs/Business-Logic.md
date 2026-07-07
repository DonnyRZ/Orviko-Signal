# Business Logic

## Orviko Trend Signal

# 1. Tujuan Dokumen

Dokumen ini menetapkan aturan keputusan sistem dalam menentukan berita yang dapat ditampilkan pada dashboard Orviko Trend Signal.

# 2. Definisi Istilah

- Media sumber: website media yang tercantum dalam daftar sumber Orviko.
- Artikel sumber: artikel yang diterbitkan pada website media sumber.
- Berita Orviko: data artikel sumber yang telah memenuhi seluruh aturan dan siap ditampilkan.
- Card berita: tampilan satu berita pada dashboard Orviko.
- Waktu publikasi: waktu artikel diterbitkan oleh media sumber.

# 3. Aturan Business Logic

## 3.1 Aturan Sumber Berita

- Artikel hanya diambil dari media yang tercantum dalam daftar sumber Orviko.
- Setiap artikel harus memiliki URL langsung menuju halaman artikel asli.
- Artikel dari media yang berbeda diperlakukan sebagai artikel yang terpisah meskipun membahas peristiwa yang sama.

## 3.2 Aturan Data Artikel Sumber

Artikel dapat dilanjutkan ke tahap pemrosesan ketika memiliki:

- Judul artikel.
- Nama media sumber.
- Waktu publikasi.
- URL artikel asli.
- Konten artikel sumber yang dapat diproses.

Artikel yang tidak memiliki salah satu data tersebut tidak ditampilkan pada dashboard.

## 3.3 Aturan Topik Teknologi

- Konten artikel diperiksa untuk menentukan keterkaitannya dengan teknologi.
- Artikel yang berkaitan dengan teknologi dapat dilanjutkan ke tahap berikutnya.
- Artikel yang tidak berkaitan dengan teknologi tidak ditampilkan pada dashboard.

## 3.4 Aturan Data Card Berita

Card berita harus memiliki:

- Judul artikel.
- Teks ringkasan yang dibuat berdasarkan konten artikel sumber.
- Thumbnail.
- Nama media sumber.
- Waktu publikasi.
- Kategori.
- URL artikel asli.

Thumbnail menggunakan gambar dari artikel sumber. Sistem menggunakan gambar fallback ketika gambar artikel sumber tidak tersedia.

## 3.5 Aturan Kategori

- Kategori ditentukan setelah konten artikel selesai diproses.
- Kategori harus berasal dari daftar kategori Orviko.
- Berita hanya ditampilkan setelah kategori berhasil ditentukan.
- Jumlah kategori untuk setiap berita ditetapkan dalam Parameter Business Logic.

## 3.6 Aturan Kebaruan

- Usia berita dihitung menggunakan waktu publikasi dari media sumber.
- Waktu pengambilan artikel tidak digunakan sebagai waktu publikasi.
- Berita ditampilkan ketika usianya masih berada dalam batas kebaruan.
- Berita yang melewati batas kebaruan tidak ditampilkan pada dashboard.
- Berita diurutkan dari waktu publikasi terbaru ke waktu publikasi terlama.

## 3.7 Aturan Duplikasi

Dua data dianggap sebagai artikel yang sama ketika keduanya merujuk pada satu artikel yang diterbitkan oleh media yang sama.

Kondisi tersebut mencakup:

- Artikel yang diambil lebih dari satu kali.
- URL yang sama dengan parameter pelacakan berbeda.
- URL berbeda yang tetap menuju artikel asli yang sama.

Aturannya:

- Satu artikel hanya menghasilkan satu card berita.
- Pengambilan ulang artikel yang sama tidak menghasilkan card baru.
- Artikel dari media berbeda tetap menghasilkan card yang terpisah.

## 3.8 Aturan Kelayakan Tampil

Berita ditampilkan pada dashboard setelah memenuhi seluruh ketentuan berikut:

- Berasal dari media dalam daftar sumber Orviko.
- Memiliki seluruh data artikel sumber yang diwajibkan.
- Berkaitan dengan teknologi.
- Memenuhi batas kebaruan.
- Tidak menghasilkan card duplikat.
- Memiliki kategori.
- Memiliki seluruh data card berita.

## 3.9 Aturan Akses Artikel Asli

- Klik pada card berita membuka URL artikel asli.
- Artikel asli dibuka pada website media sumber.
- Orviko tidak menyediakan halaman detail artikel internal.

# 4. Parameter Business Logic

## 4.1 Parameter Nilai Tunggal

| Parameter | Nilai |
|---|---|
| Batas usia berita | 48 jam sejak waktu publikasi asli |
| Acuan perhitungan usia | Waktu publikasi artikel dari media sumber |
| Zona waktu perhitungan | UTC |
| Zona waktu tampilan | Asia/Jakarta |
| Jumlah kategori per berita | 1 kategori utama |

**Aturan batas usia**

- Berita mulai memenuhi syarat ketika waktu publikasinya telah tiba.
- Berita tetap tampil sampai tepat 48 jam sejak waktu publikasi.
- Berita tidak tampil dalam feed terbaru setelah melewati 48 jam.
- Waktu pengambilan data tidak memengaruhi usia berita.

Batas 48 jam mengikuti benchmark resmi Google News untuk konten berita terbaru. (1)

**Aturan zona waktu**

Waktu dari seluruh media dinormalisasi ke UTC untuk perhitungan. Dashboard menampilkan waktu dalam zona Asia/Jakarta. Pemisahan ini mencegah kesalahan ketika sumber berasal dari negara dengan zona waktu berbeda.

**Aturan jumlah kategori**

Setiap berita memiliki tepat satu kategori utama. Keputusan ini membuat filter kategori konsisten dan mencegah satu card muncul dalam beberapa kategori pada MVP. IPTC tetap digunakan sebagai dasar controlled taxonomy, tetapi Orviko menggunakan subset yang lebih sederhana.

## 4.2 Daftar Kategori

Kategori ditentukan berdasarkan peristiwa utama yang dibahas pada judul dan bagian awal artikel.

| No. | Kategori | Cakupan |
|---|---|---|
| 1 | Artificial Intelligence | Model AI, sistem AI, aplikasi AI, machine learning, riset AI |
| 2 | Keamanan Siber | Serangan siber, kebocoran data, malware, kerentanan, perlindungan sistem |
| 3 | Software & Aplikasi | Sistem operasi, aplikasi, SaaS, bahasa pemrograman, developer tools |
| 4 | Hardware & Perangkat | Chip, server, komputer, smartphone, wearable, komponen perangkat |
| 5 | Cloud, Data & Infrastruktur | Cloud service, database, data platform, data center, infrastruktur komputasi |
| 6 | Internet, Telekomunikasi & Platform Digital | Media sosial, mesin pencari, aplikasi pesan, jaringan telekomunikasi, platform digital |
| 7 | Startup & Pendanaan | Pendirian startup, pendanaan, venture capital, accelerator, penutupan startup |
| 8 | Bisnis Teknologi | Akuisisi, pendapatan perusahaan, PHK, pergantian pimpinan, strategi bisnis, kemitraan |
| 9 | Kebijakan & Regulasi Teknologi | Undang-undang, regulasi, keputusan pengadilan, antitrust, kebijakan pemerintah, kepatuhan |

IPTC menggunakan controlled vocabulary dan struktur hierarkis agar klasifikasi berita konsisten. Daftar Orviko mengambil prinsip tersebut dengan jumlah kategori yang sesuai untuk MVP. (1, 2)

**Urutan prioritas kategori**

Ketika dua kategori memiliki tingkat relevansi yang sama, sistem menggunakan urutan berikut:

- Kebijakan & Regulasi Teknologi
- Keamanan Siber
- Startup & Pendanaan
- Bisnis Teknologi
- Artificial Intelligence
- Cloud, Data & Infrastruktur
- Hardware & Perangkat
- Internet, Telekomunikasi & Platform Digital
- Software & Aplikasi

Contoh: berita pendanaan startup AI masuk ke Startup & Pendanaan. Berita regulasi penggunaan AI masuk ke Kebijakan & Regulasi Teknologi.

## 4.3 Daftar Media Sumber

Media harus memenuhi seluruh ketentuan berikut:

- Memiliki identitas penerbit yang jelas.
- Memiliki fokus pemberitaan teknologi.
- Menampilkan judul dan waktu publikasi artikel.
- Memiliki URL langsung untuk setiap artikel.
- Memiliki proses editorial yang dapat dikenali.
- Menyediakan artikel yang dapat dibuka publik tanpa akun.
- Memisahkan konten editorial dari konten berbayar.

Kriteria tersebut mengikuti prinsip transparansi JTI serta struktur metadata artikel yang direkomendasikan Google.

**Daftar sumber MVP**

| No. | Media | Fokus Utama | URL |
|---|---|---|---|
| 1 | TechCrunch | Startup, pendanaan, AI, bisnis teknologi | https://techcrunch.com/ |
| 2 | The Verge | Perangkat, aplikasi, platform digital, AI, kebijakan teknologi | https://www.theverge.com/ |
| 3 | Ars Technica | Software, hardware, infrastruktur IT, sains, kebijakan teknologi | https://arstechnica.com/ |
| 4 | BleepingComputer | Keamanan siber, malware, kerentanan, kebocoran data | https://www.bleepingcomputer.com/ |
| 5 | InfoQ | Software engineering, arsitektur, cloud, DevOps, data, machine learning | https://www.infoq.com/ |
| 6 | VentureBeat | AI, data, cloud, cybersecurity, enterprise technology | https://venturebeat.com/ |
| 7 | DailySocial | Startup Indonesia, pendanaan, inovasi, transformasi digital | https://news.dailysocial.id/ |
| 8 | CNBC Indonesia Tech | Startup, fintech, bisnis teknologi, ekonomi digital Indonesia | https://www.cnbcindonesia.com/ |
| 9 | ANTARA Tekno | Teknologi Indonesia, perangkat, platform digital, kebijakan pemerintah | https://www.antaranews.com/ |

**Konten yang tidak diproses**

Artikel tidak diproses ketika memiliki label:

- Sponsored.
- Partner Content.
- Advertorial.
- Brand Studio.
- Press Release.

Artikel berbayar yang membutuhkan login tidak diproses. JTI menempatkan pemisahan konten editorial dan konten sponsor sebagai bagian penting dari transparansi media. (1)