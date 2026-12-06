# Aplikasi Kas Digital XI TKJ 2 - Kivy UI
# Jalankan file ini melalui PyDroid 3 setelah Kivy terpasang.

from datetime import date
import sqlite3
from pathlib import Path

from kivy.app import App
from kivy.metrics import dp
from kivy.utils import get_color_from_hex
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.popup import Popup

from database import buat_database, koneksi

BG = "#0B1220"
PANEL = "#121D2F"
PANEL2 = "#1B2A40"
ACCENT = "#4F9CF9"
GREEN = "#27C997"
RED = "#FF6B75"
TEXT = "#F2F6FC"
MUTED = "#A8B6C9"

def rupiah(value):
    return "Rp{:,.0f}".format(value).replace(",", ".")

def label(text, size=15, color=TEXT, bold=False, halign="left"):
    w = Label(text=text, font_size=dp(size), color=get_color_from_hex(color),
              bold=bold, halign=halign, valign="middle", markup=True)
    w.bind(size=lambda inst, val: setattr(inst, "text_size", (val[0], None)))
    return w

def btn(text, color=ACCENT, height=dp(48)):
    b = Button(text=text, size_hint_y=None, height=height,
               background_normal="", background_down="",
               background_color=get_color_from_hex(color),
               color=get_color_from_hex(TEXT), bold=True, font_size=dp(14))
    return b

def field(hint, multiline=False):
    return TextInput(hint_text=hint, multiline=multiline,
                    size_hint_y=None, height=dp(48),
                    background_normal="", background_active="",
                    background_color=get_color_from_hex(PANEL2),
                    foreground_color=get_color_from_hex(TEXT),
                    hint_text_color=get_color_from_hex(MUTED),
                    cursor_color=get_color_from_hex(ACCENT),
                    padding=[dp(12), dp(12)], font_size=dp(14))

class KasDigitalApp(App):
    title = "Kas Digital XI TKJ 2"

    def build(self):
        Window.clearcolor = get_color_from_hex(BG)
        buat_database()
        self.root_box = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(12))
        self.refresh_home()
        return self.root_box

    def clear(self):
        self.root_box.clear_widgets()

    def summary(self):
        conn = koneksi()
        masuk = conn.execute("SELECT COALESCE(SUM(jumlah),0) FROM transaksi").fetchone()[0]
        keluar = conn.execute("SELECT COALESCE(SUM(jumlah),0) FROM pengeluaran").fetchone()[0]
        conn.close()
        return masuk, keluar, masuk-keluar

    def refresh_home(self):
        self.clear()
        header = BoxLayout(orientation="vertical", size_hint_y=None, height=dp(70), spacing=dp(3))
        header.add_widget(label("[b]KAS DIGITAL[/b]", 25, TEXT, True))
        header.add_widget(label("XI TKJ 2  •  Catatan kas kelas", 13, MUTED))
        self.root_box.add_widget(header)

        masuk, keluar, saldo = self.summary()
        card = BoxLayout(orientation="vertical", size_hint_y=None, height=dp(142),
                         padding=dp(16), spacing=dp(7))
        card.canvas.before.clear()
        from kivy.graphics import Color, RoundedRectangle
        with card.canvas.before:
            Color(*get_color_from_hex(PANEL))
            card.bg = RoundedRectangle(pos=card.pos, size=card.size, radius=[dp(18)])
        card.bind(pos=lambda inst, val: setattr(inst.bg, "pos", val),
                  size=lambda inst, val: setattr(inst.bg, "size", val))
        card.add_widget(label("SALDO KAS SAAT INI", 12, MUTED, True))
        card.add_widget(label(f"[b]{rupiah(saldo)}[/b]", 30, GREEN if saldo >= 0 else RED, True))
        row = BoxLayout(spacing=dp(8))
        row.add_widget(label(f"[color={GREEN[1:]}]Masuk[/color]  {rupiah(masuk)}", 12))
        row.add_widget(label(f"[color={RED[1:]}]Keluar[/color]  {rupiah(keluar)}", 12))
        card.add_widget(row)
        self.root_box.add_widget(card)

        self.root_box.add_widget(label("[b]Menu utama[/b]", 16))
        grid = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(164))
        actions = [
            ("＋ Pembayaran Kas", self.payment_popup, ACCENT),
            ("− Pengeluaran", self.expense_popup, RED),
            ("Riwayat Transaksi", self.history_popup, PANEL2),
            ("Daftar Siswa", self.students_popup, PANEL2),
        ]
        for title, callback, color in actions:
            b = btn(title, color, dp(74))
            b.bind(on_release=lambda instance, cb=callback: cb())
            grid.add_widget(b)
        self.root_box.add_widget(grid)

        bottom = BoxLayout(orientation="vertical", spacing=dp(6))
        bottom.add_widget(label("[b]Transaksi terbaru[/b]", 16))
        recent = self.get_recent(5)
        if not recent:
            bottom.add_widget(label("Belum ada transaksi. Tambahkan pembayaran atau pengeluaran.", 13, MUTED))
        else:
            for item in recent:
                tanggal, tipe, nama, jumlah, ket = item
                color = GREEN if tipe == "MASUK" else RED
                sign = "+" if tipe == "MASUK" else "−"
                bottom.add_widget(label(
                    f"[color={color[1:]}][b]{sign}{rupiah(jumlah)}[/b][/color]  {nama}  [size=11][color={MUTED[1:]}]{tanggal}[/color][/size]",
                    13))
        self.root_box.add_widget(bottom)

        footer = BoxLayout(size_hint_y=None, height=dp(38))
        refresh = btn("⟳  Perbarui tampilan", PANEL2, dp(38))
        refresh.bind(on_release=lambda *_: self.refresh_home())
        footer.add_widget(refresh)
        self.root_box.add_widget(footer)

    def get_recent(self, limit=20):
        conn = koneksi()
        masuk = conn.execute("""SELECT t.tanggal,'MASUK',s.nama,t.jumlah,t.keterangan
            FROM transaksi t JOIN siswa s ON s.id=t.siswa_id""").fetchall()
        keluar = conn.execute("""SELECT tanggal,'KELUAR',kategori,jumlah,keterangan
            FROM pengeluaran""").fetchall()
        conn.close()
        return sorted(masuk + keluar, key=lambda x: (x[0],), reverse=True)[:limit]

    def popup(self, title, content, height=dp(430)):
        p = Popup(title=title, content=content, size_hint=(0.92, None),
                  height=height, auto_dismiss=True, title_size=dp(17))
        p.open()
        return p

    def payment_popup(self):
        conn = koneksi()
        students = conn.execute("SELECT id,nama FROM siswa ORDER BY nama").fetchall()
        conn.close()
        if not students:
            self.message("Data siswa belum tersedia.")
            return
        box = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(10))
        sc = ScrollView()
        form = BoxLayout(orientation="vertical", spacing=dp(9), size_hint_y=None)
        form.bind(minimum_height=form.setter("height"))
        form.add_widget(label("Pilih siswa", 13, MUTED))
        spinner = Spinner(text=f"{students[0][0]} - {students[0][1]}",
                         values=[f"{sid} - {nama}" for sid,nama in students],
                         size_hint_y=None, height=dp(48),
                         background_normal="", background_color=get_color_from_hex(PANEL2),
                         color=get_color_from_hex(TEXT))
        form.add_widget(spinner)
        amount = field("Jumlah pembayaran (contoh: 5000)")
        note = field("Keterangan (contoh: Kas Desember)")
        date_input = field("Tanggal YYYY-MM-DD (kosong = hari ini)")
        form.add_widget(amount); form.add_widget(note); form.add_widget(date_input)
        sc.add_widget(form); box.add_widget(sc)
        actions = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        cancel = btn("Batal", PANEL2); save = btn("Simpan", GREEN)
        actions.add_widget(cancel); actions.add_widget(save); box.add_widget(actions)
        pop = self.popup("Catat pembayaran kas", box, dp(390))
        cancel.bind(on_release=pop.dismiss)
        save.bind(on_release=lambda *_: self.save_payment(spinner.text, amount.text, note.text, date_input.text, pop))

    def save_payment(self, student_text, amount_text, note, date_text, pop):
        try:
            sid = int(student_text.split(" - ", 1)[0])
            amount = self.parse_amount(amount_text)
            tanggal = self.parse_date(date_text)
            note = note.strip() or "Pembayaran kas"
            conn = koneksi()
            found = conn.execute("SELECT nama FROM siswa WHERE id=?", (sid,)).fetchone()
            if not found:
                conn.close()
                raise ValueError("Siswa tidak ditemukan.")
            conn.execute("INSERT INTO transaksi(siswa_id,jumlah,tanggal,keterangan) VALUES(?,?,?,?)",
                         (sid, amount, tanggal, note))
            conn.commit(); conn.close()
            pop.dismiss()
            self.message(f"Pembayaran berhasil disimpan!\n{found[0]}\n{rupiah(amount)}")
            self.refresh_home()
        except Exception as e:
            self.message(str(e))

    def expense_popup(self):
        box = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(9))
        category = Spinner(text="ATK", values=["ATK", "Konsumsi", "Kegiatan", "Transportasi", "Lainnya"],
                          size_hint_y=None, height=dp(48),
                          background_normal="", background_color=get_color_from_hex(PANEL2),
                          color=get_color_from_hex(TEXT))
        amount = field("Jumlah pengeluaran (contoh: 15000)")
        note = field("Keterangan pengeluaran")
        date_input = field("Tanggal YYYY-MM-DD (kosong = hari ini)")
        for w in [label("Kategori",13,MUTED), category, amount, note, date_input]:
            box.add_widget(w)
        actions = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        cancel = btn("Batal", PANEL2); save = btn("Simpan", RED)
        actions.add_widget(cancel); actions.add_widget(save); box.add_widget(actions)
        pop = self.popup("Catat pengeluaran", box, dp(390))
        cancel.bind(on_release=pop.dismiss)
        save.bind(on_release=lambda *_: self.save_expense(category.text, amount.text, note.text, date_input.text, pop))

    def save_expense(self, category, amount_text, note, date_text, pop):
        try:
            amount = self.parse_amount(amount_text)
            tanggal = self.parse_date(date_text)
            note = note.strip()
            if not note:
                raise ValueError("Keterangan pengeluaran wajib diisi.")
            conn = koneksi()
            conn.execute("INSERT INTO pengeluaran(kategori,jumlah,tanggal,keterangan) VALUES(?,?,?,?)",
                         (category, amount, tanggal, note))
            conn.commit(); conn.close()
            pop.dismiss()
            self.message(f"Pengeluaran berhasil disimpan!\n{category}\n{rupiah(amount)}")
            self.refresh_home()
        except Exception as e:
            self.message(str(e))

    def parse_amount(self, raw):
        cleaned = raw.strip().lower().replace("rp", "").replace(".", "").replace(",", "").replace(" ", "")
        try:
            value = int(cleaned)
        except Exception:
            raise ValueError("Jumlah harus berupa angka. Contoh: 5000")
        if value <= 0:
            raise ValueError("Jumlah harus lebih dari 0.")
        return value

    def parse_date(self, raw):
        raw = raw.strip()
        if not raw:
            return date.today().isoformat()
        try:
            return date.fromisoformat(raw).isoformat()
        except ValueError:
            raise ValueError("Format tanggal salah. Gunakan YYYY-MM-DD.")

    def history_popup(self):
        items = self.get_recent(100)
        content = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))
        scroll = ScrollView()
        listing = BoxLayout(orientation="vertical", spacing=dp(8), size_hint_y=None)
        listing.bind(minimum_height=listing.setter("height"))
        if not items:
            listing.add_widget(label("Belum ada transaksi.", 14, MUTED))
        for tanggal, tipe, nama, jumlah, ket in items:
            color = GREEN if tipe == "MASUK" else RED
            sign = "+" if tipe == "MASUK" else "−"
            listing.add_widget(label(
                f"[b][color={color[1:]}]{sign}{rupiah(jumlah)}[/color][/b]  {tipe}\n"
                f"[size=12]{tanggal} • {nama}[/size]\n[size=12][color={MUTED[1:]}]{ket}[/color][/size]",
                13))
        scroll.add_widget(listing); content.add_widget(scroll)
        close = btn("Tutup", PANEL2, dp(44)); content.add_widget(close)
        pop = self.popup("Riwayat transaksi", content, dp(500))
        close.bind(on_release=pop.dismiss)

    def students_popup(self):
        conn = koneksi()
        students = conn.execute("SELECT id,nama,kelas FROM siswa ORDER BY nama").fetchall()
        conn.close()
        content = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))
        scroll = ScrollView()
        listing = BoxLayout(orientation="vertical", spacing=dp(6), size_hint_y=None)
        listing.bind(minimum_height=listing.setter("height"))
        for sid, nama, kelas in students:
            listing.add_widget(label(f"[b]{sid}.[/b] {nama}\n[size=11][color={MUTED[1:]}]{kelas}[/color][/size]", 13))
        scroll.add_widget(listing); content.add_widget(scroll)
        close = btn("Tutup", PANEL2, dp(44)); content.add_widget(close)
        pop = self.popup(f"Daftar siswa ({len(students)})", content, dp(520))
        close.bind(on_release=pop.dismiss)

    def message(self, text):
        content = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(12))
        content.add_widget(label(text, 15, TEXT, False, "center"))
        close = btn("OK", ACCENT, dp(44)); content.add_widget(close)
        pop = self.popup("Informasi", content, dp(190))
        close.bind(on_release=pop.dismiss)

if __name__ == "__main__":
    KasDigitalApp().run()
