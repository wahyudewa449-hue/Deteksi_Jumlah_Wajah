from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
import os

import config
import utils
from database import Database


def main():

    # ==========================================
    # Membuat folder
    # ==========================================

    utils.buat_folder()

    # ==========================================
    # Database
    # ==========================================

    db = Database()

    data = db.semua_data()

    # ==========================================
    # Nama file PDF
    # ==========================================

    nama_file = os.path.join(
        config.REPORT_FOLDER,
        "Laporan_Deteksi.pdf"
    )

    # ==========================================
    # Dokumen PDF
    # ==========================================

    pdf = SimpleDocTemplate(nama_file)

    styles = getSampleStyleSheet()

    title = styles["Title"]
    title.alignment = TA_CENTER

    heading = styles["Heading2"]

    normal = styles["Normal"]

    isi = []

    # ==========================================
    # Judul
    # ==========================================

    isi.append(
        Paragraph(
            "LAPORAN DETEKSI JUMLAH WAJAH",
            title
        )
    )

    isi.append(
        Paragraph("<br/><br/>", normal)
    )

    # ==========================================
    # Data Deteksi
    # ==========================================

    if len(data) == 0:

        isi.append(
            Paragraph(
                "Belum ada data deteksi.",
                normal
            )
        )

    else:

        for row in data:

            isi.append(
                Paragraph(f"<b>ID</b> : {row[0]}", normal)
            )

            isi.append(
                Paragraph(f"<b>Tanggal</b> : {row[1]}", normal)
            )

            isi.append(
                Paragraph(f"<b>Jam</b> : {row[2]}", normal)
            )

            isi.append(
                Paragraph(f"<b>Jumlah Wajah</b> : {row[3]}", normal)
            )

            isi.append(
                Paragraph(f"<b>Status</b> : {row[4]}", normal)
            )

            isi.append(
                Paragraph(f"<b>Screenshot</b> : {row[5]}", normal)
            )

            isi.append(
                Paragraph(f"<b>Video</b> : {row[6]}", normal)
            )

            isi.append(
                Paragraph(
                    "<br/>------------------------------------------------------------<br/>",
                    normal
                )
            )

    # ==========================================
    # Statistik
    # ==========================================

    isi.append(
        Paragraph("<br/><br/>", normal)
    )

    isi.append(
        Paragraph("STATISTIK", heading)
    )

    isi.append(
        Paragraph(
            f"Total Deteksi : {db.total_data()}",
            normal
        )
    )

    isi.append(
        Paragraph(
            f"Jumlah Maksimum Wajah : {db.jumlah_maksimum()}",
            normal
        )
    )

    isi.append(
        Paragraph(
            f"Rata-rata Wajah : {db.rata_rata()}",
            normal
        )
    )

    isi.append(
        Paragraph(
            f"Status Terbanyak : {db.status_terbanyak()}",
            normal
        )
    )

    # ==========================================
    # Simpan PDF
    # ==========================================

    pdf.build(isi)

    db.tutup()

    print("=" * 60)
    print("EXPORT PDF BERHASIL")
    print("=" * 60)
    print(f"Lokasi file : {nama_file}")


def export_pdf():
    main()

if __name__ == "__main__":
    export_pdf()