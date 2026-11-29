# Aplikasi Kas Digital

**Judul:** Sistem Pengelolaan Kas Kelas Berbasis Python

## Deskripsi
Aplikasi ini membantu pengurus kelas mencatat data siswa, pembayaran kas, riwayat transaksi, total pemasukan, dan status pembayaran bulanan. Data disimpan secara lokal menggunakan SQLite.

## Fitur
- CRUD (tambah, tampil, ubah, hapus) data siswa.
- Pencatatan pembayaran kas.
- Riwayat transaksi.
- Laporan total pemasukan dan rincian pembayaran.
- Pemeriksaan status pembayaran bulan berjalan berdasarkan target kas per siswa.

## Struktur folder
```text
kas_digital/
|-- main.py
|-- database.py
|-- siswa.py
|-- transaksi.py
|-- laporan.py
|-- README.md
|-- kas_digital.db  (dibuat otomatis saat program dijalankan)
```

## Cara menjalankan di PyDroid 3
1. Ekstrak folder proyek.
2. Simpan semua file `.py` dalam satu folder.
3. Buka `main.py` menggunakan PyDroid 3.
4. Tekan tombol Run.
5. Database `kas_digital.db` dibuat otomatis.

Tidak memerlukan instalasi library tambahan karena menggunakan modul bawaan Python.

## Alur pengujian
1. Tambahkan beberapa siswa.
2. Tampilkan dan ubah data siswa.
3. Catat pembayaran salah satu siswa.
4. Buka riwayat pembayaran.
5. Buka laporan total pemasukan dan status pembayaran bulan ini.

## Catatan
Status bulan ini membandingkan total transaksi siswa pada bulan berjalan dengan target kas yang dimasukkan saat laporan dibuka. Pastikan tanggal perangkat benar.

## Daftar siswa XI TKJ 2
Database akan otomatis diisi dengan 37 nama siswa kelas XI TKJ 2 berdasarkan daftar peserta yang diberikan, saat program pertama kali dijalankan dan tabel siswa masih kosong. Kelas setiap siswa diatur sebagai `XI TKJ 2`.

Jika database lama sudah berisi data siswa, daftar awal tidak akan dimasukkan ulang agar data yang sudah ada tidak tertimpa. Untuk menggunakan daftar otomatis pada instalasi baru, jalankan program dengan database baru/kosong.
