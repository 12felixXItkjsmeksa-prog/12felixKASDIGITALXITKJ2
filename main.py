from database import buat_database
from siswa import menu_siswa
from transaksi import menu_transaksi
from laporan import menu_laporan

def menu_utama():
    buat_database()
    while True:
        print("\n" + "=" * 42)
        print("          APLIKASI KAS DIGITAL")
        print("=" * 42)
        print("1. Kelola Data Siswa")
        print("2. Pembayaran Kas")
        print("3. Laporan Kas")
        print("4. Keluar")
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            menu_siswa()
        elif pilihan == "2":
            menu_transaksi()
        elif pilihan == "3":
            menu_laporan()
        elif pilihan == "4":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")

if __name__ == "__main__":
    menu_utama()
