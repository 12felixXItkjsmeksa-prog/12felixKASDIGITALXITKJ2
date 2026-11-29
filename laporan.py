from datetime import date
from database import koneksi

def menu_laporan():
    while True:
        print("\n--- MENU LAPORAN ---")
        print("1. Total pemasukan kas")
        print("2. Rincian pembayaran")
        print("3. Status pembayaran bulan ini")
        print("4. Kembali")
        pilih = input("Pilih: ").strip()

        if pilih == "1":
            total_pemasukan()
        elif pilih == "2":
            rincian_pembayaran()
        elif pilih == "3":
            status_bulan_ini()
        elif pilih == "4":
            break
        else:
            print("Pilihan tidak valid.")

def total_pemasukan():
    conn = koneksi()
    total = conn.execute("SELECT COALESCE(SUM(jumlah), 0) FROM transaksi").fetchone()[0]
    banyak = conn.execute("SELECT COUNT(*) FROM transaksi").fetchone()[0]
    conn.close()
    print(f"\nJumlah transaksi : {banyak}")
    print(f"Total pemasukan  : Rp{total:,}")

def rincian_pembayaran():
    conn = koneksi()
    data = conn.execute("""
        SELECT siswa.nama, siswa.kelas, SUM(transaksi.jumlah)
        FROM transaksi
        JOIN siswa ON siswa.id = transaksi.siswa_id
        GROUP BY siswa.id, siswa.nama, siswa.kelas
        ORDER BY siswa.nama
    """).fetchall()
    conn.close()

    print("\n--- RINCIAN PEMBAYARAN PER SISWA ---")
    if not data:
        print("Belum ada pembayaran.")
        return
    for nama, kelas, total in data:
        print(f"{nama} ({kelas}) : Rp{total:,}")

def status_bulan_ini():
    bulan_ini = date.today().strftime("%Y-%m")
    try:
        target = int(input("Target kas per siswa bulan ini (rupiah): "))
        if target <= 0:
            print("Target harus lebih dari nol.")
            return
    except ValueError:
        print("Target harus berupa angka.")
        return

    conn = koneksi()
    data = conn.execute("""
        SELECT siswa.id, siswa.nama, siswa.kelas,
               COALESCE(SUM(CASE WHEN substr(transaksi.tanggal, 1, 7) = ?
                                 THEN transaksi.jumlah ELSE 0 END), 0)
        FROM siswa
        LEFT JOIN transaksi ON transaksi.siswa_id = siswa.id
        GROUP BY siswa.id, siswa.nama, siswa.kelas
        ORDER BY siswa.nama
    """, (bulan_ini,)).fetchall()
    conn.close()

    print(f"\n--- STATUS KAS BULAN {bulan_ini} ---")
    if not data:
        print("Belum ada data siswa.")
        return

    for id_siswa, nama, kelas, sudah in data:
        sisa = max(target - sudah, 0)
        status = "LUNAS" if sisa == 0 else f"BELUM LUNAS (kurang Rp{sisa:,})"
        print(f"{nama} ({kelas}) : bayar Rp{sudah:,} - {status}")
