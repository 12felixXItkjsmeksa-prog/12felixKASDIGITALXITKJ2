import sqlite3

NAMA_DATABASE = "kas_digital.db"

# Daftar siswa XI TKJ 2 berdasarkan jadwal/daftar peserta yang diberikan.
# Nama hanya dimasukkan otomatis jika tabel siswa masih kosong.
SISWA_XI_TKJ_2 = [
    "ADIFIAN HAFEEZ NOUFAL MAULANA",
    "ALDRICH FREDERICA PURNAMA PUTRA",
    "ALVIN FIQIH PANGESTU",
    "ARYA WIRANANTA",
    "AURA NISSRINA ALIYA ZISKIND",
    "CHELVIN AYUB SYAH PUTRA",
    "DEBBY QUEENA PUTRI HTUN",
    "DESTA AULYA HELA ABDILA",
    "FAHIMA IZZUL FIKRI",
    "FARDAN CAHYO SUGIARTO",
    "FAREEL ANDHIKA PRATAMA",
    "FELIX REVIANO PRATAMA PUTRA",
    "GIO PUTRA FAJAR ANTONIO",
    "HANDY DIO FERDINAND",
    "HILWA AZWA AMALIYAH",
    "HOBART FAZAILYA MUSTHOFA",
    "JAVIER ZUFAR BYAKTA",
    "KEYSA GRESILDA SYAFABILA",
    "M DAFFA ADLIANSYAH",
    "MOCH ZAIDAN HELMI FATASKA",
    "MOH ZAINAL ARIFIN MUSTOPA",
    "MUH. RAFIF ALVIS MAULANA PUTRA",
    "MUHAMMAD BAIHAQI KAYZAN",
    "MUHAMMAD GILANG RAHMANA",
    "MUHAMMAD RIZQI AL RAYYAN IRAWAN",
    "NUR AINIL LUBNA ZULFAHMI",
    "OSCAR YEREMIA",
    "PURWADIKA SURYA ALBASIT",
    "RANJIB TOYIB ALJABAR",
    "SALSABILA SYIFA AZ ZAHRA",
    "SUKMA DWI NUR INDASAH",
    "SYAHMI EZHAR FEBRIANO",
    "TANGGUH DARWISY MUHAMMAD",
    "VANO DWIKI ARDELON",
    "VIRLY APRILIA WARDANI",
    "ZAZKIA ARUM ZALINA",
    "ZILBIAN DIANORHAS",
]


def koneksi():
    """Membuka koneksi database dan mengaktifkan foreign key."""
    conn = sqlite3.connect(NAMA_DATABASE)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def buat_database():
    """Membuat tabel dan mengisi daftar awal siswa XI TKJ 2."""
    conn = koneksi()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            kelas TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transaksi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            siswa_id INTEGER NOT NULL,
            jumlah INTEGER NOT NULL CHECK(jumlah > 0),
            tanggal TEXT NOT NULL,
            keterangan TEXT,
            FOREIGN KEY (siswa_id) REFERENCES siswa(id)
        )
    """)

    jumlah_siswa = cursor.execute("SELECT COUNT(*) FROM siswa").fetchone()[0]
    if jumlah_siswa == 0:
        cursor.executemany(
            "INSERT INTO siswa (nama, kelas) VALUES (?, ?)",
            [(nama, "XI TKJ 2") for nama in SISWA_XI_TKJ_2]
        )

    conn.commit()
    conn.close()
