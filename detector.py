import cv2
import os
import config


class FaceDetector:

    def __init__(self):

        # Lokasi model Haar Cascade
        model_path = os.path.join(
            config.MODEL_FOLDER,
            "haarcascade_frontalface_default.xml"
        )

        # Memuat model
        self.detector = cv2.CascadeClassifier(model_path)

        # Cek apakah model berhasil dimuat
        if self.detector.empty():
            raise FileNotFoundError(
                f"Model tidak ditemukan:\n{model_path}"
            )

    def detect(self, frame):

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = self.detector.detectMultiScale(
            gray,
            scaleFactor=config.SCALE_FACTOR,
            minNeighbors=config.MIN_NEIGHBORS,
            minSize=config.MIN_SIZE
        )

        return faces