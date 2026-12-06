APLIKASI KAS DIGITAL XI TKJ 2 - KIVY

Fitur:
- Dashboard saldo kas (pemasukan, pengeluaran, saldo)
- Catat pembayaran kas siswa
- Catat pengeluaran kas
- Riwayat transaksi
- Daftar siswa XI TKJ 2
- SQLite database lokal

CARA MENJALANKAN DI ANDROID:
1. Ekstrak ZIP.
2. Buka PyDroid 3.
3. Pastikan dukungan Kivy terpasang pada PyDroid 3. Jika belum, pasang plugin/dukungan Kivy resmi yang tersedia untuk versi PyDroid Anda.
4. Buka folder kas_digital.
5. Jalankan main.py.

Catatan:
- main.py adalah antarmuka grafis Kivy.
- database.py, siswa.py, transaksi.py, laporan.py tetap disertakan sebagai modul proyek sebelumnya.
- Database kas_digital.db akan dibuat di folder proyek.
- Untuk data yang sudah ada, salin kas_digital.db lama ke folder kas_digital versi Kivy terlebih dahulu.
- Nama dan ejaan siswa mengikuti daftar proyek sebelumnya; periksa kembali dengan daftar sekolah.
- Tampilan Kivy membutuhkan runtime Kivy. Jika Kivy tidak tersedia di instalasi PyDroid Anda, jalankan di lingkungan Python yang sudah memiliki Kivy.

Mengubah menjadi APK:
Build APK Kivy biasanya dilakukan menggunakan Buildozer di lingkungan Linux/WSL atau layanan build yang kompatibel. PyDroid 3 digunakan untuk menjalankan dan menguji file Python, bukan langsung membuat APK.
