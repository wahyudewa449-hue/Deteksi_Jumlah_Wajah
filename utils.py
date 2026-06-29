import os
from datetime import datetime

import config


def datetime_now():

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def tanggal():

    return datetime.now().strftime("%d-%m-%Y")


def jam():

    return datetime.now().strftime("%H:%M:%S")


def timestamp():

    return datetime.now().strftime("%Y%m%d_%H%M%S")


def buat_folder():

    os.makedirs("Screenshot", exist_ok=True)

    os.makedirs("Video", exist_ok=True)

    os.makedirs("Log", exist_ok=True)

    os.makedirs(config.REPORT_FOLDER, exist_ok=True)