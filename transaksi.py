from datetime import date
from database import koneksi

def catat_pembayaran():
    print("\n--- PEMBAYARAN KAS ---")
    conn = koneksi()
    siswa = conn.execute("SELECT id, nama, kelas FROM siswa ORDER BY nama").fetchall()

    if not siswa:
        print("Belum ada siswa. Tambahkan data siswa terlebih dahulu.")
        conn.close()
        return

    print("{:<5} {:<25} {:<12}".format("ID", "NAMA", "KELAS"))
    print("-" * 45)
    for item in siswa:
        print("{:<5} {:<25} {:<12}".format(item[0], item[1], item[2]))

    try:
        id_siswa = int(input("\nID siswa yang membayar: "))
        jumlah = int(input("Jumlah pembayaran (rupiah): "))
        if jumlah <= 0:
            print("Jumlah pembayaran harus lebih dari nol.")
            conn.close()
            return
    except ValueError:
        print("ID dan jumlah pembayaran harus berupa angka.")
        conn.close()
        return

    ada = conn.execute("SELECT id FROM siswa WHERE id = ?", (id_siswa,)).fetchone()
    if ada is None:
        print("ID siswa tidak ditemukan.")
        conn.close()
        return

    keterangan = input("Keterangan (contoh: Kas November): ").strip()
    tanggal = date.today().isoformat()

    conn.execute("""
        INSERT INTO transaksi (siswa_id, jumlah, tanggal, keterangan)
        VALUES (?, ?, ?, ?)
    """, (id_siswa, jumlah, tanggal, keterangan))
    conn.commit()
    conn.close()
    print("Pembayaran berhasil disimpan.")

def riwayat_pembayaran():
    conn = koneksi()
    data = conn.execute("""
        SELECT transaksi.id, siswa.nama, transaksi.jumlah,
               transaksi.tanggal, transaksi.keterangan
        FROM transaksi
        JOIN siswa ON siswa.id = transaksi.siswa_id
        ORDER BY transaksi.id DESC
    """).fetchall()
    conn.close()

    print("\n--- RIWAYAT PEMBAYARAN ---")
    if not data:
        print("Belum ada transaksi.")
        return

    for id_trx, nama, jumlah, tanggal, keterangan in data:
        print(f"#{id_trx} | {tanggal} | {nama} | Rp{jumlah:,} | {keterangan or '-'}")

def menu_transaksi():
    while True:
        print("\n--- MENU TRANSAKSI ---")
        print("1. Catat pembayaran")
        print("2. Riwayat pembayaran")
        print("3. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            catat_pembayaran()
        elif pilih == "2":
            riwayat_pembayaran()
        elif pilih == "3":
            break
        else:
            print("Pilihan tidak valid.")
