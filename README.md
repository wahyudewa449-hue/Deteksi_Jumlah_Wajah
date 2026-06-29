# Sistem Monitoring Jumlah Wajah

## Deskripsi
Sistem Monitoring Jumlah Wajah adalah aplikasi berbasis Python yang digunakan untuk mendeteksi jumlah wajah secara real-time menggunakan kamera. Sistem ini dibuat menggunakan OpenCV dan CustomTkinter sebagai antarmuka pengguna.

## Fitur
- Deteksi jumlah wajah secara real-time
- Menampilkan status NORMAL, WARNING, dan DANGER
- Screenshot otomatis
- Perekaman video
- Penyimpanan data ke database SQLite
- Export laporan ke Excel
- Export laporan ke PDF
- Tampilan GUI modern menggunakan CustomTkinter

## Bahasa Pemrograman
- Python 3

## Library
- OpenCV
- CustomTkinter
- Pillow
- OpenPyXL
- ReportLab
- SQLite3

## Cara Menjalankan

Install library

```bash
pip install -r requirements.txt
```

Menjalankan aplikasi

```bash
python gui.py
```

## Struktur Project

```
Model/
Report/
Screenshot/
Video/
Log/

camera.py
config.py
database.py
detector.py
export_excel.py
export_pdf.py
gui.py
logger.py
recorder.py
report.py
```
