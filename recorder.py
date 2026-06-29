import cv2
import os
from datetime import datetime
import config


class Recorder:

    def __init__(self, fps=20):

        # Membuat folder Video jika belum ada
        os.makedirs(config.VIDEO_FOLDER, exist_ok=True)

        # Nama file berdasarkan tanggal & jam
        sekarang = datetime.now()

        self.nama_file = sekarang.strftime("%Y-%m-%d_%H-%M-%S") + ".mp4"

        self.file_path = os.path.join(
            config.VIDEO_FOLDER,
            self.nama_file
        )

        self.fps = fps

        self.writer = None

    # ======================================
    # Simpan frame ke video
    # ======================================

    def write(self, frame):

        if self.writer is None:

            tinggi, lebar = frame.shape[:2]

            fourcc = cv2.VideoWriter_fourcc(*"mp4v")

            self.writer = cv2.VideoWriter(
                self.file_path,
                fourcc,
                self.fps,
                (lebar, tinggi)
            )

        self.writer.write(frame)

    # ======================================
    # Tutup video
    # ======================================

    def release(self):

        if self.writer is not None:

            self.writer.release()

    # ======================================
    # Mengembalikan nama file video
    # ======================================

    def get_filename(self):

        return self.file_path