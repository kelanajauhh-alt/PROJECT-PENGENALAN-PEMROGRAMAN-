"""Program Manajemen Keuangan Sederhana."""
from laporan import menu_laporan, tampilkan_ringkasan
from penyimpanan import muat_data, simpan_data
from transaksi import tambah_transaksi


def main():
    data = muat_data()
    while True:
        print("\n=== MANAJEMEN KEUANGAN ===")
        print("1. Tambah pemasukan")
        print("2. Tambah pengeluaran")
        print("3. Laporan harian/bulanan/tahunan")
        print("4. Lihat semua transaksi dan sisa uang")
        print("0. Keluar")
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tambah_transaksi(data, "pemasukan")
            simpan_data(data)
        elif pilihan == "2":
            tambah_transaksi(data, "pengeluaran")
            simpan_data(data)
        elif pilihan == "3":
            menu_laporan(data)
        elif pilihan == "4":
            tampilkan_ringkasan(data, "Semua Transaksi")
        elif pilihan == "0":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak ada.")


if __name__ == "__main__":
    main()
