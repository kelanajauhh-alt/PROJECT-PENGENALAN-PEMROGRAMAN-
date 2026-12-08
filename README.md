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

## 4. Panduan Menjalankan Program
Jalankan program dari direktori proyek dengan perintah:

```bash
python main.py
```

pada sebagian instalasi windows, perintah berikut dapat digunakan:

```bash
py main.py
```

setelah berjalan, program menampilkan menu utama:

```text
=== MANAJEMEN KEUANGAN ===
1. Tambah pemasukan
2. Tambah pengeluaran
3. Laporan harian/bulanan/tahunan
4. Lihat semua transaksi dan sisa uang
0. Keluar
pilih menu:
```

pilih nomor menu sesuai kebutuhan. untuk mencatat transaksi, masukkan tanggal, jumlah, dan keterangan sesuai petunjuk yang muncul di terminal.

## 5. Dokumentasi Teknis

### 5.1 Struktur File

| File | Tanggung jawab |
|---|---|
| `main.py` | Menampilkan menu utama, menerima pilihan pengguna, dan menghubungkan fungsi dari modul lain. |
| `transaksi.py` | Memvalidasi input tanggal dan jumlah serta menambahkan transaksi pemasukan atau pengeluaran ke data. |
| `penyimpanan.py` | Membaca dan menyimpan data transaksi ke file JSON `data_keuangan.json`. |
| `laporan.py` | Memfilter transaksi berdasarkan periode, menampilkan ringkasan, serta menghitung total pemasukan, total pengeluaran, dan sisa uang. |

### 5.2 Penyimpanan Data

Data disimpan dalam file `data_keuangan.json` di direktori kerja program. Jika file belum tersedia, program memulai dengan daftar transaksi kosong. File akan dibuat atau diperbaharui ketika data disimpan.

setiap transaksi mmemiliki struktur data seperti berikut:

```json
{
  "tanggal": "2026-12-08",
  "jenis": "pemasukan",
  "jumlah": "500000",
  "keterangan": "modal awal"
}
```

Jika file JSON yang sudah ada tidak dapat dibaca karena formatnya rusak, program menghentikan proses dan menampilkan pesan agar file diperiiksa. Hal ini membantu mencegah data lama tertimpa secara tidak sengaja. Jika tidak aa transaksi yang cocok dengan laporan, program menampilkan pesan `Belum ada transaksi`.

### 5.3 Alur Utama Program

```mermaid
flowchart TD
    A([Mulai]) --> B[Muat data dari data_keuangan.json]
    B --> C[Tampilkan menu utama]
    C --> D{Pilihan pengguna}
    D -->|1 Pemasukan| E[Input tanggal]
    D -->|2 Pengeluaran| E
    D -->|3 Laporan| F[Pilih harian, bulanan, atau tahunan]
    D -->|4 Semua transaksi| G[Tampilkan seluruh transaksi dan ringkasan]
    D -->|0 Keluar| H([Selesai])
    D -->|Pilihan lain| I[Tampilkan pesan pilihan tidak ada]
    I --> C

    E --> J{Tanggal valid atau dikosongkan?}
    J -->|Tidak| E
    J -->|Ya| K[Input jumlah]
    K --> L{Bilangan bulat lebih dari 0?}
    L -->|Tidak| K
    L -->|Ya| M[Input keterangan]
    M --> N[Tambahkan transaksi ke data]
    N --> O[Simpan data ke JSON]
    O --> C

    F --> P[Masukkan periode sesuai format]
    P --> Q{Format periode valid?}
    Q -->|Tidak| R[Tampilkan pesan format salah]
    R --> C
    Q -->|Ya| S[Filter transaksi berdasarkan periode]
    S --> T[Tampilkan transaksi dan ringkasan periode]
    T --> C

    G --> U[Hitung total pemasukan, pengeluaran, dan sisa uang]
    U --> C
```

### 5.4 Penjelasan Perhitungan 

Program menghitung sisa uang dengan rumus:

**Sisa uang = Total pemasukan - Total pengeluaran**

Pada laporan periode, rumus tersebut diterapkan hanya pada transaksi yang termasuk dalam periode terpilih. pada menu suluruh transaksi, perhitungan dilakukan terhadap semua transaksi yang tersimpan.

## 6. Daftar kontributor

| No. | Nama | NIM | Akun GitHub |
|---:|---|---|---|
| 1 | MUH FAKHRII WALIVIANSYAH TOLIGAGA | 260211060040 | [https://github.com/kelanajauhh-alt] |
| 2 | MUH RAFIF PRATAMA KOROMPOT | 260211060039 | [https://github.com/Apiip26] |
| 3 | BAGUS FADHIL | 260211060070 | [https://github.com/bagus-fadhil] |

**Project Maintainer:** MUH FAKHRII WALIVIANSYAH TOLIGAGA

## Repository

[PROJECT-PENGENALAN-PEMROGRAMAN-](https://github.com/kelanajauhh-alt/PROJECT-PENGENALAN-PEMROGRAMAN-)
