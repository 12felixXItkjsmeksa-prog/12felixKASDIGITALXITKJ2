from database import koneksi

def tampilkan_siswa():
    conn = koneksi()
    data = conn.execute("SELECT id,nama,kelas FROM siswa ORDER BY id").fetchall()
    conn.close()
    print("\n--- DAFTAR SISWA ---")
    if not data:
        print("Belum ada data siswa.")
        return
    for sid, nama, kelas in data:
        print(f"{sid:>2}. {nama} ({kelas})")

def tambah_siswa():
    nama = input("Nama siswa: ").strip()
    if not nama:
        print("Nama tidak boleh kosong.")
        return
    kelas = input("Kelas [XI TKJ 2]: ").strip() or "XI TKJ 2"
    conn = koneksi()
    conn.execute("INSERT INTO siswa(nama,kelas) VALUES (?,?)", (nama, kelas))
    conn.commit()
    conn.close()
    print("Siswa berhasil ditambahkan.")
