import os
import cv2
from datetime import datetime
import config


class Screenshot:

    def __init__(self):
        self.folder = config.SCREENSHOT_FOLDER
        os.makedirs(self.folder, exist_ok=True)

    def simpan(self, frame):

        sekarang = datetime.now()

        nama_file = sekarang.strftime("%Y-%m-%d_%H-%M-%S") + ".jpg"

        lokasi = os.path.join(self.folder, nama_file)

        cv2.imwrite(lokasi, frame)

        return lokasi