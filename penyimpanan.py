"""Menyimpan dan membaca data transaksi (file JSON)."""
import json
import os

NAMA_FILE = "data_keuangan.json"


def muat_data():
    """Membaca semua transaksi. Kalau file belum ada, hasilnya list kosong."""
    if not os.path.exists(NAMA_FILE):
        return []
    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        # File rusak: hentikan program supaya data lama tidak tertimpa
        raise SystemExit(f"File {NAMA_FILE} rusak. Periksa atau ganti namanya.")


def simpan_data(data):
    """Menyimpan semua transaksi ke file."""
    with open(NAMA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
