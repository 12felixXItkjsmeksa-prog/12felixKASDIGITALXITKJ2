from datetime import date
from database import koneksi
from siswa import tampilkan_siswa

def input_rupiah(prompt="Jumlah rupiah: "):
    raw = input(prompt).strip().replace("Rp", "").replace("rp", "").replace(".", "").replace(",", "")
    try:
        nilai = int(raw)
        if nilai <= 0:
            raise ValueError
        return nilai
    except ValueError:
        print("Jumlah harus angka positif. Contoh: 5000")
        return None

def input_tanggal():
    raw = input("Tanggal YYYY-MM-DD [hari ini]: ").strip()
    if not raw:
        return date.today().isoformat()
    try:
        return date.fromisoformat(raw).isoformat()
    except ValueError:
        print("Format tanggal salah. Contoh: 2026-12-06")
        return None

def catat_pembayaran():
    print("\n=== CATAT PEMBAYARAN KAS ===")
    tampilkan_siswa()
    try:
        sid = int(input("Masukkan ID siswa: ").strip())
        if sid <= 0:
            raise ValueError
    except ValueError:
        print("ID harus berupa angka positif.")
        return
    conn = koneksi()
    siswa = conn.execute("SELECT nama FROM siswa WHERE id=?", (sid,)).fetchone()
    conn.close()
    if not siswa:
        print("ID siswa tidak ditemukan.")
        return
    jumlah = input_rupiah("Jumlah pembayaran (Rp): ")
    if jumlah is None:
        return
    ket = input("Keterangan [Pembayaran kas]: ").strip() or "Pembayaran kas"
    tanggal = input_tanggal()
    if tanggal is None:
        return
    conn = koneksi()
    conn.execute("INSERT INTO transaksi(siswa_id,jumlah,tanggal,keterangan) VALUES(?,?,?,?)",
                 (sid, jumlah, tanggal, ket))
    conn.commit()
    conn.close()
    print(f"BERHASIL: pembayaran {siswa[0]} sebesar Rp{jumlah:,} tersimpan.")

def catat_pengeluaran():
    print("\n=== CATAT PENGELUARAN KAS ===")
    kategori = input("Kategori (ATK/konsumsi/kegiatan): ").strip()
    if not kategori:
        print("Kategori wajib diisi.")
        return
    jumlah = input_rupiah("Jumlah pengeluaran (Rp): ")
    if jumlah is None:
        return
    ket = input("Keterangan: ").strip()
    if not ket:
        print("Keterangan wajib diisi.")
        return
    tanggal = input_tanggal()
    if tanggal is None:
        return
    conn = koneksi()
    conn.execute("INSERT INTO pengeluaran(kategori,jumlah,tanggal,keterangan) VALUES(?,?,?,?)",
                 (kategori, jumlah, tanggal, ket))
    conn.commit()
    conn.close()
    print(f"BERHASIL: pengeluaran Rp{jumlah:,} tersimpan.")

def riwayat_transaksi():
    conn = koneksi()
    masuk = conn.execute("""SELECT t.tanggal,'MASUK',s.nama,t.jumlah,t.keterangan
        FROM transaksi t JOIN siswa s ON s.id=t.siswa_id""").fetchall()
    keluar = conn.execute("SELECT tanggal,'KELUAR',kategori,jumlah,keterangan FROM pengeluaran").fetchall()
    conn.close()
    semua = masuk + keluar
    semua.sort(key=lambda x: x[0], reverse=True)
    print("\n=== RIWAYAT KAS ===")
    if not semua:
        print("Belum ada transaksi.")
        return
    for tanggal, tipe, nama, jumlah, ket in semua:
        print(f"{tanggal} | {tipe:<6} | {nama} | Rp{jumlah:,} | {ket}")
