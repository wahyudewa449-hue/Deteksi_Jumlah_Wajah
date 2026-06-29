from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
import os

import config
import utils
from database import Database


def main():

    # Membuat folder jika belum ada
    utils.buat_folder()

    # Membuka database
    db = Database()

    # Mengambil seluruh data
    data = db.semua_data()

    # Membuat workbook
    workbook = Workbook()

    # Sheet aktif
    sheet = workbook.active
    sheet.title = "Laporan Deteksi"

    # ==========================================
    # Header
    # ==========================================

    header = [
        "ID",
        "Tanggal",
        "Jam",
        "Jumlah Wajah",
        "Status",
        "Screenshot",
        "Video"
    ]

    sheet.append(header)

    # Membuat header menjadi bold dan rata tengah
    for cell in sheet[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal="center")

    # ==========================================
    # Isi data
    # ==========================================

    for row in data:
        sheet.append(row)

    # ==========================================
    # Simpan file Excel
    # ==========================================

    nama_file = os.path.join(
        config.REPORT_FOLDER,
        "Laporan_Deteksi.xlsx"
    )

    workbook.save(nama_file)

    

    print("Lokasi absolut:", os.path.abspath(nama_file))
    print("File ada:", os.path.exists(nama_file))

    db.tutup()

    print("=" * 60)
    print("EXPORT EXCEL BERHASIL")
    print("=" * 60)
    print(f"Lokasi file : {nama_file}")


def export_excel():
    main()

if __name__ == "__main__":
    export_excel()