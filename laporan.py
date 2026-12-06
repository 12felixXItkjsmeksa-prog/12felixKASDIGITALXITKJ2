from database import koneksi

def laporan_kas():
    conn = koneksi()
    masuk = conn.execute("SELECT COALESCE(SUM(jumlah),0) FROM transaksi").fetchone()[0]
    keluar = conn.execute("SELECT COALESCE(SUM(jumlah),0) FROM pengeluaran").fetchone()[0]
    count_masuk = conn.execute("SELECT COUNT(*) FROM transaksi").fetchone()[0]
    count_keluar = conn.execute("SELECT COUNT(*) FROM pengeluaran").fetchone()[0]
    conn.close()
    print("\n=== RINGKASAN KAS ===")
    print(f"Jumlah pembayaran : {count_masuk}")
    print(f"Total pemasukan  : Rp{masuk:,}")
    print(f"Jumlah pengeluaran: {count_keluar}")
    print(f"Total pengeluaran: Rp{keluar:,}")
    print("------------------------------")
    print(f"SALDO KAS        : Rp{masuk-keluar:,}")
