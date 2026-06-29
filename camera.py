import cv2

import config


class Camera:

    def __init__(self):

        self.camera = cv2.VideoCapture(config.CAMERA_INDEX)

        if not self.camera.isOpened():

            raise Exception("Kamera gagal dibuka.")

    def read(self):

        return self.camera.read()

    def release(self):

        self.camera.release()