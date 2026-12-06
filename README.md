# Aplikasi Kas Digital XI TKJ 2

Aplikasi Python sederhana untuk mencatat **pembayaran kas siswa** dan **pengeluaran kas kelas**.

## Cara menjalankan di PyDroid 3
1. Ekstrak ZIP.
2. Pastikan `main.py`, `database.py`, `siswa.py`, `transaksi.py`, dan `laporan.py` berada dalam satu folder.
3. Buka `main.py` di PyDroid 3 lalu tekan Run (▶).
4. Pilih menu 1 untuk pembayaran atau menu 2 untuk pengeluaran.

## Cara mencatat pembayaran
Menu 1 → masukkan ID siswa → jumlah rupiah (misalnya 5000) → keterangan → tanggal (kosong = hari ini).

## Cara mencatat pengeluaran
Menu 2 → kategori → jumlah rupiah → keterangan → tanggal (kosong = hari ini).

## Saldo
Menu 4 menampilkan total pembayaran, total pengeluaran, dan saldo kas (pemasukan dikurangi pengeluaran).

## Database
`kas_digital.db` dibuat otomatis di folder program. Daftar 37 siswa XI TKJ 2 ditambahkan hanya saat tabel siswa masih kosong. Jika sudah ada database lama, program akan menggunakan database tersebut dan menambahkan tabel pengeluaran jika belum tersedia.

**Penting:** Cadangkan file `kas_digital.db` sebelum mengganti atau mengedit program. Jangan hapus database jika ingin mempertahankan transaksi.
