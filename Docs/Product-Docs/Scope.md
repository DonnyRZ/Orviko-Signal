# Scope MVP

## Orviko Trend Signal

# 1. Tujuan Dokumen

Dokumen ini menetapkan fitur dan batasan Orviko Trend Signal pada tahap MVP agar pengembangan tetap fokus dan tidak melebar ke fitur lanjutan.

Fokus utama MVP adalah:

> Mengumpulkan, mengelola, dan menampilkan berita teknologi terbaru dalam satu dashboard yang rapi dan mudah dijelajahi.

# 2. Scope MVP

## 2.1 Cakupan Konten

Konten yang tersedia dalam MVP mencakup:

- Berita dan informasi terbaru mengenai teknologi.
- Berita dari beberapa sumber eksternal.
- Topik yang masih berada dalam kategori teknologi.
- Informasi yang memenuhi kriteria kebaruan yang ditetapkan oleh produk.
- Informasi sumber asli dari setiap berita.

Kategori teknologi dapat mencakup:

- Artificial Intelligence.
- Software dan aplikasi.
- Startup teknologi.
- Perusahaan teknologi.
- Produk dan perangkat teknologi.
- Internet dan platform digital.
- Cybersecurity.
- Data dan cloud.
- Perkembangan industri teknologi lainnya.

Daftar kategori final dapat disesuaikan sebelum pengembangan.

## 2.2 Dashboard Berita Teknologi

MVP menyediakan halaman utama berupa dashboard berita teknologi.

Fitur yang termasuk:

- Feed berita teknologi terbaru.
- Tampilan kumpulan berita dalam bentuk card.
- Judul berita.
- Ringkasan singkat berita.
- Thumbnail berita menggunakan gambar dari artikel sumber atau gambar fallback.
- Nama sumber berita.
- Waktu publikasi.
- Kategori berita.
- Urutan berita berdasarkan kebaruan.
- Ketika berita diklik, pengguna langsung diarahkan ke artikel pada website sumber asli.

Dashboard menjadi halaman utama yang digunakan pengguna untuk menemukan informasi teknologi terbaru.

## 2.3 Filter Kategori

Pengguna dapat menyaring berita berdasarkan kategori teknologi.

Fitur yang termasuk:

- Melihat seluruh berita.
- Memilih satu kategori teknologi.
- Melihat berita yang sesuai dengan kategori yang dipilih.
- Memilih kategori lain atau kembali menampilkan semua berita.

MVP belum menyediakan filter yang kompleks atau kombinasi banyak parameter.

## 2.4 Akses Sumber Berita Asli

Ketika pengguna mengklik berita pada dashboard, sistem langsung membuka halaman artikel pada website sumber asli.

Orviko tidak menyediakan halaman detail artikel internal pada tahap MVP.

## 2.5 Pengumpulan Berita

MVP mencakup proses pengambilan berita teknologi secara otomatis dan berkala dari berbagai media yang telah dipilih.

Cakupannya:

- Mengambil data artikel dari lebih dari satu media.
- Memproses setiap artikel sebagai berita yang terpisah.
- Mengambil informasi yang diperlukan untuk card berita.
- Membersihkan dan memeriksa data sebelum ditampilkan.
- Mencegah artikel yang sama tampil berulang kali.
- Menyimpan data berita agar dapat ditampilkan pada dashboard.
- Memperbarui dashboard dengan berita terbaru.

Alur fungsionalnya:

> Website sumber → Pengambilan berita otomatis → Pemrosesan dan penyimpanan data → Dashboard Orviko → Pengguna klik berita → Website sumber asli

Pengalihan pengguna ke website sumber asli bukan bagian dari proses pengambilan data.

Proses pengambilan dan pengolahan berita terjadi sebelum berita ditampilkan pada dashboard.

## 2.6 Kebaruan Berita

MVP hanya menampilkan berita yang masih dianggap terbaru berdasarkan aturan produk.

Cakupannya:

- Memeriksa waktu publikasi berita.
- Memisahkan berita terbaru dari berita lama.
- Mengurutkan berita berdasarkan waktu publikasi.
- Menghindari berita lama muncul sebagai berita baru.
- Menentukan batas usia berita yang dapat ditampilkan.

Definisi dan aturan detail mengenai “berita terbaru” belum ditentukan dalam dokumen ini.

## 2.7 Pengelolaan Berita Duplikat

MVP harus mencegah berita yang sama tampil berulang kali secara tidak terkendali.

Cakupannya:

- Mengidentifikasi berita yang identik.
- Mengurangi artikel duplikat dari sumber yang sama.
- Menghindari satu berita tampil berkali-kali karena proses pengambilan ulang.

Penanganan beberapa media yang membahas kejadian sama akan ditentukan pada pembahasan business logic.

## 2.8 Tampilan Responsif

Orviko Trend Signal berbentuk web app responsif yang dapat digunakan melalui browser pada:

- Laptop.
- Smartphone.

Tampilan dashboard akan menyesuaikan ukuran layar perangkat tanpa memerlukan aplikasi desktop atau aplikasi mobile native.

## 2.9 Kondisi Dasar Antarmuka

MVP mencakup tampilan untuk kondisi berikut:

- Berita sedang dimuat.
- Berita berhasil ditampilkan.
- Belum ada berita yang tersedia.
- Berita gagal dimuat.
- Kategori yang dipilih belum memiliki berita.

# 3. Daftar Fitur MVP

| No. | Fitur | Cakupan |
|---|---|---|
| 1 | Dashboard berita | Menampilkan feed berita teknologi terbaru |
| 2 | Card berita | Menampilkan informasi ringkas setiap berita |
| 3 | Filter kategori | Menyaring berita berdasarkan kategori teknologi |
| 4 | Akses sumber berita asli | Mengarahkan pengguna langsung ke artikel pada website sumber ketika berita diklik |
| 5 | Berita dari berbagai media | Menampilkan berita dari berbagai media sebagai card berita yang terpisah. |
| 6 | Seleksi topik teknologi | Membatasi konten agar tetap relevan dengan niche teknologi |
| 7 | Seleksi berita terbaru | Menampilkan berita berdasarkan aturan kebaruan |
| 8 | Pengurutan berita | Mengurutkan berita berdasarkan waktu publikasi |
| 9 | Pengelolaan duplikat | Mencegah berita yang sama tampil berulang kali |
| 10 | Tampilan responsif | Web app responsif yang dapat digunakan dengan baik melalui laptop dan smartphone. |
| 11 | Loading, empty, dan error state | Menampilkan kondisi dasar ketika data belum atau gagal tersedia |

# 4. Out of Scope MVP

## 4.1 Prediksi dan Analisis Tren

MVP belum mencakup:

- Prediksi suatu berita akan viral.
- Prediksi jumlah views yang akan diperoleh.
- Viral score.
- Trend score.
- Ranking berdasarkan potensi viral.
- Analisis pertumbuhan popularitas suatu topik.
- Analisis tren lintas platform.
- Analisis sentimen.
- Analisis kompetitor.
- Insight atau rekomendasi berbasis data lanjutan.

## 4.2 Pembuatan Konten dengan AI

MVP belum mencakup:

- Pembuatan Utas secara otomatis.
- Konversi berita menjadi Utas.
- Rekomendasi hook Utas.
- Rekomendasi angle konten.
- Pembuatan caption.
- Pembuatan variasi Utas.
- Penyesuaian gaya bahasa pengguna.
- Penilaian kualitas Utas.
- Penyuntingan Utas menggunakan AI.
- Publikasi Utas secara otomatis.

## 4.3 Personalisasi

MVP belum mencakup:

- Rekomendasi berita personal.
- Feed berdasarkan minat pengguna.
- Preferensi kategori per pengguna.
- Sistem pembelajaran dari perilaku pengguna.
- Rekomendasi berdasarkan histori konten.
- Rekomendasi berdasarkan akun Threads pengguna.
- Dashboard yang berbeda untuk setiap pengguna.

Semua pengguna melihat kumpulan berita yang sama berdasarkan kategori dan kebaruan.

## 4.4 Integrasi Threads

MVP belum mencakup:

- Login menggunakan akun Threads.
- Menghubungkan akun Threads.
- Mengambil data akun Threads.
- Mengambil histori Utas pengguna.
- Mengambil jumlah views Utas.
- Analisis performa Utas.
- Mengunggah Utas langsung ke Threads.
- Menjadwalkan Utas.
- Memantau engagement Threads.

## 4.5 Fitur Akun Pengguna

MVP belum mencakup:

- Registrasi akun.
- Login dan logout.
- Profil pengguna.
- Pengaturan preferensi.
- Riwayat aktivitas.
- Penyimpanan berita favorit.
- Bookmark.
- Koleksi berita pribadi.
- Sinkronisasi data antarperangkat.

Fitur akun dapat dipertimbangkan setelah kebutuhan personalisasi atau penyimpanan pengguna muncul.

## 4.6 Notifikasi

MVP belum mencakup:

- Notifikasi berita terbaru.
- Notifikasi tren.
- Push notification.
- Notifikasi email.
- Notifikasi WhatsApp.
- Notifikasi berdasarkan kategori.
- Alert ketika suatu topik mulai populer.

## 4.7 Pencarian dan Eksplorasi Lanjutan

MVP belum mencakup:

- Pencarian berita dengan kata kunci.
- Filter berdasarkan tanggal.
- Filter berdasarkan sumber.
- Filter berdasarkan popularitas.
- Kombinasi beberapa filter.
- Trending topics.
- Halaman eksplorasi khusus.
- Rekomendasi artikel terkait.
- Riwayat pencarian.

Filter pada MVP dibatasi pada kategori berita.

## 4.8 Interaksi Sosial

MVP belum mencakup:

- Like.
- Komentar.
- Rating berita.
- Follow pengguna.
- Follow topik.
- Berbagi koleksi.
- Forum atau komunitas.
- Diskusi antar pengguna.

## 4.9 Model Bisnis dan Pembayaran

MVP awal belum mencakup:

- Paket berlangganan.
- Payment gateway.
- Free trial.
- Pembatasan fitur berdasarkan paket.
- Sistem kredit.
- Iklan.
- Affiliate link.
- Dashboard billing.
- Invoice dan pengelolaan pembayaran.

Validasi fungsi utama produk dilakukan sebelum monetisasi dikembangkan.

## 4.10 Platform Tambahan

MVP belum mencakup:

- Aplikasi Android native.
- Aplikasi iOS native.
- Aplikasi desktop.
- Browser extension.
- Integrasi Slack.
- Integrasi Discord.
- Integrasi Telegram.
- Integrasi WhatsApp.
- API publik untuk pihak ketiga.

MVP hanya tersedia dalam bentuk aplikasi web.

## 4.11 Pengelolaan Editorial Lanjutan

MVP belum mencakup:

- Artikel original yang ditulis oleh tim Orviko.
- Editor atau kurator berita manual.
- Newsletter.
- Opini editorial.
- Liputan eksklusif.
- Wawancara.
- Konten berbayar dari media.
- Sistem kontributor.
- Moderasi konten pengguna.

## 4.12 Dukungan di Luar Niche Teknologi

MVP belum mencakup berita dari niche:

- Politik.
- Olahraga.
- Hiburan.
- Gaya hidup.
- Kesehatan.
- Keuangan umum.
- Otomotif nonteknologi.
- Berita lokal umum.
- Topik lain yang tidak memiliki keterkaitan relevan dengan teknologi.