# Manajemen Keuangan

**Aplikasi Pencatatan dan Pengeluaran Berbasis Python**

## 1. Pendahuluan

Manajemen keuangan adalah aplikasi sederhana berbasis Python yang digunakan untuk mencatat pemasukan dan pengeluaran. Program berjalan melalui antarmuka terminal (Command Line Interface/CLI). Pengguna dapat menambahkan transaksi, melihat laporan berdasarkan periode harian, bulanan, atau tahunan, serta melihat seluruh transaksi dan saldo bersih.

Data transaksi disimpan secara lokal dalam file
`data_keuangan.json` dengan format JSON. Dengan demikian, transaksi yang sudah dsimpan dapat dimuat kembali ketika program dijalankan.

## 2. Fitur Utama

### 2.1 Tambah Pemasukan

Fitur ini digunakan untuk mencatat modal awal maupun pemasukan tambahan. Dalam kode saat ini, keduanya di catat  dengan jenis transaksi `pemasukan`; program belum menetapkan aturan khusus bahwa transaksi pemasukan pertama harus menjadi modal awal. Data yang diminta meliputi:

- **Tanggal:** menggunakan format `YYYY-MM-DD`. Jika dikosongkan, program otomatis menggunakan tanggal saat ini.
- **Jumlah:** nominal pemasukan dalam rupiah. Nilai harus berupa bilangan bulat lebih dari 0.
- **Keterangan:** informasi singkat mengenai pemasukan. Jika dikosongkan, program menyimpan tanda `-`.

### 2.2 Tambah Pengeluaran

Fitur ini digunakan untuk mencatat pengeluaran. Data yang diminta sama seperti pencatatan pemasukan, yaitu tanggal, jumlah, dan keterangan. Nominal harus berupa bilangan bulat lebih dari 0, Tanda titik dapat digunakan sebagai pemisah ribuan, misalnya `50.000`.

**Catatan perilaku program:** pada versi kode saat ini, program belum memblokir pencatatan pengeluaran ketika belum ada pemasukan atau ketika jumlah pengeluaran melebihi pemasukan. Jika hasil perhitungan saldo negatif, program menampilkan pesan peringatan pada ringkasan transaksi.

### 2.3 Laporan Keuangan
