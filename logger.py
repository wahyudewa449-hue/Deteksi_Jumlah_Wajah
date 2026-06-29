import os

from datetime import datetime


class Logger:

    def __init__(self):

        os.makedirs("Log", exist_ok=True)

        self.filename = "Log/log.txt"

    def write(self, pesan):

        waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        teks = f"[{waktu}] {pesan}"

        print(teks)

        with open(self.filename, "a", encoding="utf-8") as f:

            f.write(teks + "\n")