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

Fitur ini menyediakan tiga jenis periode laporan:

- **Harian:** mengunakan format `YYYY-MM-DD`, misalnya `2026-12-08`.
- **Bulanan:** menggunakan format `YYYY-MM`, misalnya `2026-12`.
- **Tahunan:** menggunakan format `YYYY`, misalnya `2026`.

Program menyaring transaksi berdasarkan periode yang dipilih, kemudian menampilkan daftar transaksi, total pemasukan, total pengeluaran, dan selisih pemasukan dengan pengeluaran pada periode tersebut. Perhitungan yang digunakan adalah penjumlahan, bukan rata-rata. Sisa uang pada laporan periode hanya dihitung dari transaksi di dalam periode terpilih; program belum menghitung saldo berjalan dengan membawa saldo dari periode sebelumnya. Jika tidak ada transaksi yang cocok dengan periode, program menampilkan pesan bahwa belum ada transaksi.

### 2.4 Lihat Semua transaksi dan Sisa Uang 

Fitur ini menampilkan seluruh transaksi yang tersimpan, diurutkan berdasarkan tanggal, kemudian menghitung:

-Total pemasukan.
-Total pengeluaran
-Sisa uang, yaitu total pemasukan dikurangi total pengeluaran.

Jika sisa uang bernilai negatif, program menampilkan peringatan bahwa pengeluaran lebih besar daripada pemasukan. Pada menu ini, perhitungan dilakukan terhadap semua transaksi yang tersimpan.

### 2.5 Keluar

Menu ini mengakhiri program.

## 3.Panduan Instalasi

### 3.1 Persyaratan

-python 3.
-Git (untuk mengunduh repository melalui terminal).
-Terminal/comman Prompt atau Visual Studio Code.\

Program menggunakan modul bawaan python (`datetime`, `json`, dan `os`), sehingga tidak memerlukan instalasi library eksternal.

### 3.2 Mengunduh Repository

Jalankan perintah berikut di terminal:

```bash
git clone  https://github.com/kelanajauhh-alt/PROJECT-PENGENALAN-PEMROGRAMAN-.git
cd PROJECT-PENGENALAN-PEMROGRAMAN-
```
