from database import koneksi

def tambah_siswa():
    print("\n--- TAMBAH SISWA ---")
    nama = input("Nama siswa: ").strip()
    kelas = input("Kelas: ").strip()

    if not nama or not kelas:
        print("Nama dan kelas wajib diisi.")
        return

    conn = koneksi()
    conn.execute("INSERT INTO siswa (nama, kelas) VALUES (?, ?)", (nama, kelas))
    conn.commit()
    conn.close()
    print("Data siswa berhasil ditambahkan.")

def tampilkan_siswa():
    conn = koneksi()
    data = conn.execute("SELECT id, nama, kelas FROM siswa ORDER BY nama").fetchall()
    conn.close()

    print("\n--- DATA SISWA ---")
    if not data:
        print("Belum ada data siswa.")
        return
    print("{:<5} {:<25} {:<12}".format("ID", "NAMA", "KELAS"))
    print("-" * 45)
    for id_siswa, nama, kelas in data:
        print("{:<5} {:<25} {:<12}".format(id_siswa, nama, kelas))

def ubah_siswa():
    tampilkan_siswa()
    try:
        id_siswa = int(input("\nMasukkan ID siswa yang diubah: "))
    except ValueError:
        print("ID harus berupa angka.")
        return

    conn = koneksi()
    data = conn.execute("SELECT nama, kelas FROM siswa WHERE id = ?", (id_siswa,)).fetchone()
    if data is None:
        print("Siswa tidak ditemukan.")
        conn.close()
        return

    nama_baru = input("Nama baru (kosong = tetap): ").strip() or data[0]
    kelas_baru = input("Kelas baru (kosong = tetap): ").strip() or data[1]
    conn.execute("UPDATE siswa SET nama = ?, kelas = ? WHERE id = ?",
                 (nama_baru, kelas_baru, id_siswa))
    conn.commit()
    conn.close()
    print("Data siswa berhasil diperbarui.")

def hapus_siswa():
    tampilkan_siswa()
    try:
        id_siswa = int(input("\nMasukkan ID siswa yang dihapus: "))
    except ValueError:
        print("ID harus berupa angka.")
        return

    conn = koneksi()
    pernah_bayar = conn.execute(
        "SELECT COUNT(*) FROM transaksi WHERE siswa_id = ?", (id_siswa,)
    ).fetchone()[0]

    if pernah_bayar:
        print("Siswa tidak dapat dihapus karena sudah memiliki riwayat pembayaran.")
    else:
        hasil = conn.execute("DELETE FROM siswa WHERE id = ?", (id_siswa,))
        conn.commit()
        print("Data siswa berhasil dihapus." if hasil.rowcount else "Siswa tidak ditemukan.")
    conn.close()

def menu_siswa():
    while True:
        print("\n--- MENU DATA SISWA ---")
        print("1. Tambah siswa")
        print("2. Tampilkan siswa")
        print("3. Ubah siswa")
        print("4. Hapus siswa")
        print("5. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            tambah_siswa()
        elif pilih == "2":
            tampilkan_siswa()
        elif pilih == "3":
            ubah_siswa()
        elif pilih == "4":
            hapus_siswa()
        elif pilih == "5":
            break
        else:
            print("Pilihan tidak valid.")
