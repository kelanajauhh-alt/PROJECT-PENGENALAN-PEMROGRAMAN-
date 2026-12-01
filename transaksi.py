"""Input pemasukan dan pengeluaran."""
from datetime import date, datetime


def input_jumlah():
    """Meminta jumlah uang sampai inputnya benar. Contoh: 50000 atau 50.000"""
    while True:
        teks = input("Jumlah (Rp): ").strip().replace(".", "")
        if teks.isdecimal() and int(teks) > 0:
            return int(teks)
        print("Masukkan angka bulat lebih dari 0.")


def input_tanggal():
    """Meminta tanggal. Kalau dikosongkan, dipakai tanggal hari ini."""
    while True:
        teks = input("Tanggal (YYYY-MM-DD, Enter = hari ini): ").strip()
        if teks == "":
            return date.today().isoformat()
        try:
            return datetime.strptime(teks, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("Format salah. Contoh: 2026-12-01")


def tambah_transaksi(data, jenis):
    """Menambah satu transaksi. jenis = 'pemasukan' atau 'pengeluaran'."""
    print(f"\n--- Tambah {jenis.title()} ---")
    tanggal = input_tanggal()
    jumlah = input_jumlah()
    keterangan = input("Keterangan: ").strip() or "-"
    data.append({
        "tanggal": tanggal,
        "jenis": jenis,
        "jumlah": jumlah,
        "keterangan": keterangan,
    })
    print(f"{jenis.title()} berhasil dicatat.")
