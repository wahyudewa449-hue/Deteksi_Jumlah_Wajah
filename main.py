import cv2
import time

import config
import utils

from camera import Camera
from detector import FaceDetector
from database import Database
from logger import Logger
from screenshot import Screenshot
from recorder import Recorder


# ==========================================
# Menentukan status ruangan
# ==========================================
def get_status(jumlah):

    if jumlah <= config.NORMAL_LIMIT:
        return "NORMAL"

    elif jumlah <= config.WARNING_LIMIT:
        return "RAMAI"

    else:
        return "PENUH"


# ==========================================
# Program Utama
# ==========================================
def main():

    # Membuat folder yang diperlukan
    utils.buat_folder()

    # ======================================
    # Inisialisasi Kamera
    # ======================================
    try:
        kamera = Camera()

    except Exception as e:
        print("Gagal membuka kamera :", e)
        return

    # ======================================
    # Inisialisasi Face Detector
    # ======================================
    try:
        detektor = FaceDetector()

    except Exception as e:
        print("Gagal memuat model :", e)
        kamera.release()
        return

    # ======================================
    # Inisialisasi Modul
    # ======================================
    db = Database()
    logger = Logger()
    screenshot = Screenshot()

    # Recorder otomatis membuat file video
    # saat frame pertama diterima
    recorder = Recorder()

    # ======================================
    # Variabel Program
    # ======================================
    jumlah_sebelumnya = -1
    jumlah_maksimum = 0

    prev_time = time.time()

    print("=" * 60)
    print("      SISTEM DETEKSI JUMLAH WAJAH")
    print("=" * 60)
    print("Kamera berhasil dijalankan...")
    print("Rekaman video aktif...")
    print("Tekan tombol Q untuk keluar.")
    print("=" * 60)

    # ======================================
    # LOOP UTAMA
    # ======================================
    while True:

        # Membaca frame dari kamera
        berhasil, frame = kamera.read()

        if not berhasil:
            print("Frame kamera gagal dibaca.")
            break

        # ==================================
        # Deteksi wajah
        # ==================================
        daftar_wajah = detektor.detect(frame)

        jumlah_wajah = len(daftar_wajah)

        # ==================================
        # Hitung FPS
        # ==================================
        current_time = time.time()

        fps = 1 / (current_time - prev_time)

        prev_time = current_time

        # ==================================
        # Update jumlah maksimum
        # ==================================
        if jumlah_wajah > jumlah_maksimum:
            jumlah_maksimum = jumlah_wajah

        # ==================================
        # Bagian B dimulai dari sini
        # ==================================
                # ==================================
        # Screenshot + Database + Logger
        # ==================================
        if jumlah_wajah != jumlah_sebelumnya:
            # Menentukan status ruangan
         status = get_status(jumlah_wajah)

            # ==================================
        # Screenshot + Database + Logger
        # ==================================
        if jumlah_wajah != jumlah_sebelumnya:

            # Menentukan status ruangan
            status = get_status(jumlah_wajah)

            # Simpan screenshot
            file_screenshot = screenshot.simpan(frame)

            # Nama file video
            file_video = recorder.get_filename()

            # Simpan ke database
            db.simpan(
                jumlah_wajah,
                status,
                file_screenshot,
                file_video
            )

            # Simpan log
            logger.write(
                f"Jumlah wajah berubah menjadi {jumlah_wajah} ({status})"
            )

            jumlah_sebelumnya = jumlah_wajah

        # ==================================
        # Rekam video
        # ==================================
        recorder.write(frame)

        # ==================================
        # Status
        # ==================================
        status = get_status(jumlah_wajah)

        # ==================================
        # Gambar kotak wajah
        # ==================================
        for nomor, (x, y, w, h) in enumerate(daftar_wajah, start=1):

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                config.BOX_COLOR,
                config.BOX_THICKNESS
            )

            cv2.putText(
                frame,
                f"Face {nomor}",
                (x, y - 10),
                config.FONT,
                0.5,
                config.FACE_ID_COLOR,
                2
            )

        # ==================================
        # Informasi
        # ==================================
        cv2.putText(
            frame,
            f"Jumlah Wajah : {jumlah_wajah}",
            (10, 30),
            config.FONT,
            config.FONT_SCALE,
            config.TEXT_COLOR,
            config.FONT_THICKNESS
        )

        cv2.putText(
            frame,
            f"Maksimum : {jumlah_maksimum}",
            (10, 60),
            config.FONT,
            config.FONT_SCALE,
            config.INFO_COLOR,
            config.FONT_THICKNESS
        )

        cv2.putText(
            frame,
            f"Status : {status}",
            (10, 90),
            config.FONT,
            config.FONT_SCALE,
            config.STATUS_COLOR,
            config.FONT_THICKNESS
        )

        cv2.putText(
            frame,
            f"FPS : {fps:.2f}",
            (10, 120),
            config.FONT,
            config.FONT_SCALE,
            (255, 255, 255),
            config.FONT_THICKNESS
        )

        cv2.putText(
            frame,
            utils.tanggal(),
            (10, 150),
            config.FONT,
            0.6,
            config.DATE_COLOR,
            2
        )

        cv2.putText(
            frame,
            utils.jam(),
            (10, 180),
            config.FONT,
            0.6,
            config.DATE_COLOR,
            2
        )

        # ==================================
        # Tampilkan Frame
        # ==================================
        cv2.imshow(config.WINDOW_NAME, frame)

        # Keluar jika tombol Q ditekan
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    # ======================================
    # Tutup Program
    # ======================================
    logger.write("Program dihentikan.")

    recorder.release()

    db.tutup()

    kamera.release()

    cv2.destroyAllWindows()


# ==========================================
# Jalankan Program
# ==========================================
if __name__ == "__main__":
    main()