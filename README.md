# Manajemen Keuangan

**Aplikasi Pencatatan Dan Pengeluaran Berbasis Python**

## 1. Pendahuluan

Manajemen keuangan adalah aplikasi sederhana berbasis Python yang digunakan untuk mencatat pemasukan dan pengeluaran. Program berjalan melalui antarmuka terminal (Command Line Interface/CLI). Pengguna dapat menambahkan transaksi, melihat laporan berdasarkan periode harian, bulanan, atau tahunan, serta melihat seluruh transaksi dan saldo bersih.

Data transaksi disimpan secara lokal dalam file
`data_keuangan.json` dengan format JSON. Dengan demikian, transaksi yang sudah dsimpan dapat dimuat kembali ketika program dijalankan.

## 2. Fitur Utama

### 2.1 Tambah Pemasukan

Fitur ini digunakan untuk mencatat modal awal maupun pemasukan tambahan. Dalam kode saat ini, keduanya di catat  dengan jenis transaksi `pemasukan`; program belum menetapkan aturan khusus bahwa transaksi pemasukan pertama harus menjadi modal awal. Data yang diminta meliputi:

- **Tanggal:** menggunakan format `YYY-MM-DD`. Jika dikosongkan, program otomatis menggunakan tanggal saat ini.
- **Jumlah:** nominal pemasukan dalam rupiah. Nilai harus berupa bilangan bulat lebih dari 0.
- **Keterangan:** informasi singkat mengenai pemasukan. Jika dikosongkan, program menyimpan tanda `-`.
