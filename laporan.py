"""Laporan harian, bulanan, tahunan, dan sisa uang."""
from datetime import datetime

# pilihan: (nama, format untuk datetime, contoh untuk pengguna)
PERIODE = {
    "1": ("Harian", "%Y-%m-%d", "2026-12-01"),
    "2": ("Bulanan", "%Y-%m", "2026-12"),
    "3": ("Tahunan", "%Y", "2026"),
}


def format_rupiah(angka):
    """Mengubah 1500000 menjadi 'Rp 1.500.000'."""
    tanda = "-" if angka < 0 else ""
    return f"{tanda}Rp {abs(angka):,}".replace(",", ".")


def hitung_total(data):
    """Menghasilkan (total pemasukan, total pengeluaran, sisa)."""
    masuk = sum(t["jumlah"] for t in data if t["jenis"] == "pemasukan")
    keluar = sum(t["jumlah"] for t in data if t["jenis"] == "pengeluaran")
    return masuk, keluar, masuk - keluar


def tampilkan_ringkasan(data, judul):
    """Menampilkan daftar transaksi beserta total dan sisanya."""
    print(f"\n===== {judul} =====")
    if not data:
        print("Belum ada transaksi.")
        return
    for t in sorted(data, key=lambda t: t["tanggal"]):
        simbol = "+" if t["jenis"] == "pemasukan" else "-"
        print(f"{t['tanggal']}  {simbol} {format_rupiah(t['jumlah'])}  ({t['keterangan']})")

    masuk, keluar, sisa = hitung_total(data)
    print("-" * 40)
    print(f"Total pemasukan   : {format_rupiah(masuk)}")
    print(f"Total pengeluaran : {format_rupiah(keluar)}")
    print(f"Sisa uang         : {format_rupiah(sisa)}")
    if sisa < 0:
        print("Peringatan: pengeluaran lebih besar dari pemasukan!")


def menu_laporan(data):
    """Memilih periode laporan: harian, bulanan, atau tahunan."""
    print("\n1. Harian\n2. Bulanan\n3. Tahunan")
    pilihan = input("Pilih periode: ").strip()
    if pilihan not in PERIODE:
        print("Pilihan tidak ada.")
        return

    nama, format_tanggal, contoh = PERIODE[pilihan]
    teks = input(f"Masukkan periode (contoh {contoh}): ").strip()
    try:
        kunci = datetime.strptime(teks, format_tanggal).strftime(format_tanggal)
    except ValueError:
        print("Format salah.")
        return

    # Tanggal "2026-12-01" diawali "2026-12" (bulan) dan "2026" (tahun)
    hasil = [t for t in data if t["tanggal"].startswith(kunci)]
    tampilkan_ringkasan(hasil, f"Laporan {nama} {kunci}")