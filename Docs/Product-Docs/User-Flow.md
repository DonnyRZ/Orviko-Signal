# User Flow

## Orviko Trend Signal

# 1. Tujuan Dokumen

Dokumen ini menjelaskan alur pengguna saat menggunakan Orviko Trend Signal pada tahap MVP.

User flow dibatasi pada aktivitas utama pengguna dalam:

- Membuka dashboard berita teknologi.
- Melihat berita terbaru.
- Menyaring berita berdasarkan kategori.
- Membuka artikel pada website sumber asli.

Dokumen ini tidak membahas proses teknis pengambilan, pemrosesan, atau penyimpanan data berita.

# 2. Pengguna Utama

Pengguna dalam user flow ini adalah pengunjung Orviko Trend Signal yang ingin menemukan berita teknologi terbaru melalui dashboard.

Pada tahap MVP:

- Pengguna tidak perlu melakukan registrasi.
- Pengguna tidak perlu login.
- Pengguna tidak memiliki dashboard personal.
- Seluruh pengguna melihat kumpulan berita yang sama.

# 3. Titik Masuk Pengguna

Pengguna memulai penggunaan Orviko Trend Signal dengan membuka alamat web Orviko melalui browser pada:

- Laptop.
- Smartphone.

Setelah halaman dibuka, pengguna langsung diarahkan ke dashboard berita teknologi.

Tidak terdapat halaman login, onboarding, atau pemilihan preferensi pada tahap MVP.

# 4. User Flow Utama

## 4.1 Membuka Dashboard

Alur:

1. Pengguna membuka website Orviko Trend Signal.
2. Sistem menampilkan kondisi loading selama berita sedang dimuat.
3. Sistem menampilkan dashboard setelah data berita tersedia.
4. Pengguna melihat feed berita teknologi terbaru.
5. Berita ditampilkan dalam bentuk card.
6. Berita diurutkan berdasarkan waktu publikasi, dari yang terbaru.

Informasi yang dapat dilihat pada setiap card berita mencakup:

- Thumbnail.
- Judul berita.
- Ringkasan singkat.
- Sumber media.
- Waktu publikasi.
- Kategori berita.

Alur ringkas:

Pengguna membuka website → Berita sedang dimuat → Dashboard ditampilkan → Pengguna melihat feed berita teknologi terbaru

## 4.2 Menjelajahi Feed Berita

Setelah dashboard tampil:

1. Pengguna melihat card berita yang tersedia.
2. Pengguna menggulir halaman untuk melihat berita lainnya.
3. Pengguna membaca informasi singkat pada setiap card.
4. Pengguna menentukan berita yang dianggap menarik atau relevan.

Alur ringkas:

Dashboard ditampilkan → Pengguna melihat card berita → Pengguna menggulir feed → Pengguna memilih berita

## 4.3 Membuka Artikel dari Sumber Asli

Ketika pengguna menemukan berita yang ingin dibaca:

1. Pengguna mengklik card berita.
2. Sistem mengarahkan pengguna ke halaman artikel pada website sumber asli.
3. Pengguna membaca artikel pada website sumber tersebut.

Orviko tidak menyediakan halaman detail artikel internal pada tahap MVP.

Alur ringkas:

Pengguna memilih berita → Pengguna mengklik card → Website sumber asli dibuka → Pengguna membaca artikel

# 5. User Flow Filter Kategori

## 5.1 Memilih Kategori

Pengguna dapat menggunakan filter kategori untuk mempersempit berita yang ditampilkan.

Alur:

1. Pengguna membuka dashboard.
2. Pengguna melihat daftar kategori yang tersedia.
3. Pengguna memilih satu kategori.
4. Sistem menampilkan berita yang sesuai dengan kategori tersebut.
5. Pengguna menjelajahi card berita dalam kategori yang dipilih.
6. Pengguna dapat mengklik berita untuk membuka website sumber asli.

Alur ringkas:

Dashboard → Pengguna memilih kategori → Berita disaring → Pengguna melihat hasil kategori → Pengguna membuka berita → Website sumber asli

## 5.2 Mengganti Kategori

Setelah memilih kategori tertentu:

1. Pengguna memilih kategori lain.
2. Sistem mengganti kumpulan berita yang ditampilkan.
3. Dashboard menampilkan berita sesuai kategori baru.

Alur ringkas:

Kategori aktif  
→ Pengguna memilih kategori lain → Berita diperbarui → Kategori baru ditampilkan

## 5.3 Kembali ke Seluruh Berita

Pengguna dapat menghapus filter kategori.

Alur:

1. Pengguna sedang melihat berita dalam kategori tertentu.
2. Pengguna memilih opsi untuk melihat seluruh berita.
3. Sistem menghapus filter kategori.
4. Dashboard kembali menampilkan seluruh berita teknologi terbaru.

Alur ringkas:

Kategori aktif  
→ Pengguna memilih semua berita → Filter dihapus → Seluruh berita ditampilkan

# 6. User Flow Kondisi Antarmuka

## 6.1 Berita Sedang Dimuat

Kondisi ini terjadi ketika pengguna membuka dashboard dan data berita belum selesai ditampilkan.

Alur:

Pengguna membuka website → Sistem menampilkan loading state → Data tersedia → Dashboard ditampilkan

Loading state memberikan informasi bahwa berita sedang dipersiapkan dan halaman belum mengalami kegagalan.

## 6.2 Berita Berhasil Ditampilkan

Kondisi ini terjadi ketika data berita berhasil dimuat.

Alur:

Loading selesai → Card berita ditampilkan → Pengguna dapat menjelajahi dashboard

Pengguna dapat:

- Menggulir feed.
- Memilih kategori.
- Mengklik card berita.
- Membuka website sumber asli.

## 6.3 Belum Ada Berita

Kondisi ini terjadi ketika belum ada berita yang dapat ditampilkan pada dashboard.

Alur:

Pengguna membuka dashboard → Sistem tidak menemukan berita → Empty state ditampilkan

Sistem menampilkan informasi bahwa berita belum tersedia.

Tidak terdapat card berita yang dapat dibuka oleh pengguna.

## 6.4 Berita Gagal Dimuat

Kondisi ini terjadi ketika dashboard tidak dapat menampilkan data berita.

Alur:

Pengguna membuka dashboard → Proses pemuatan gagal → Error state ditampilkan

Sistem memberikan informasi bahwa berita gagal dimuat.

Pengguna dapat mencoba memuat ulang halaman.

## 6.5 Kategori Belum Memiliki Berita

Kondisi ini terjadi ketika pengguna memilih kategori yang belum memiliki berita.

Alur:

Pengguna memilih kategori → Tidak ada berita pada kategori tersebut → Empty state kategori ditampilkan

Pengguna dapat:

- Memilih kategori lain.
- Kembali melihat seluruh berita.

# 7. Alur Utama End-to-End

Alur lengkap penggunaan Orviko Trend Signal pada tahap MVP:

Pengguna membuka website Orviko  
→ Sistem menampilkan loading state  
→ Dashboard berita teknologi ditampilkan  
→ Pengguna melihat feed berita terbaru  
→ Pengguna menggulir card berita  
→ Pengguna dapat memilih kategori  
→ Sistem menampilkan berita sesuai kategori  
→ Pengguna memilih salah satu berita  
→ Pengguna mengklik card berita  
→ Sistem membuka website sumber asli  
→ Pengguna membaca artikel pada website sumber

# 8. Alternatif Alur Pengguna

## Alternatif A: Membuka Berita Tanpa Filter

Buka website → Lihat seluruh berita → Pilih berita → Klik card → Buka website sumber asli

## Alternatif B: Membuka Berita Berdasarkan Kategori

Buka website → Pilih kategori → Lihat berita kategori → Pilih berita → Klik card → Buka website sumber asli

## Alternatif C: Tidak Ada Berita dalam Kategori

Buka website → Pilih kategori → Tidak ada berita → Pilih kategori lain atau kembali ke seluruh berita

## Alternatif D: Berita Gagal Dimuat

Buka website → Berita gagal dimuat → Error state ditampilkan → Pengguna memuat ulang halaman

# 9. Batasan User Flow MVP

User flow MVP tidak mencakup:

- Registrasi akun.
- Login dan logout.
- Pengaturan preferensi pengguna.
- Pencarian berita menggunakan kata kunci.
- Bookmark atau penyimpanan berita.
- Like, komentar, dan rating.
- Rekomendasi berita personal.
- Pembuatan Utas.
- Integrasi akun Threads.
- Publikasi konten ke Threads.
- Notifikasi.
- Pembayaran atau berlangganan.
- Halaman detail artikel internal Orviko.