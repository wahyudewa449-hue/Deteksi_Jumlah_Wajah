import sqlite3
from datetime import datetime
import config


class Database:

    # ==========================================
    # Constructor
    # ==========================================
    def __init__(self):

        self.conn = sqlite3.connect(config.DATABASE_NAME)
        self.cursor = self.conn.cursor()

        self.create_table()

    # ==========================================
    # Membuat tabel
    # ==========================================
    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS deteksi(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            tanggal TEXT,

            jam TEXT,

            jumlah INTEGER,

            status TEXT,

            screenshot TEXT,

            video TEXT

        )
        """)

        self.conn.commit()

    # ==========================================
    # Simpan data
    # ==========================================
    def simpan(self, jumlah, status, screenshot, video):

        sekarang = datetime.now()

        tanggal = sekarang.strftime("%d-%m-%Y")
        jam = sekarang.strftime("%H:%M:%S")

        self.cursor.execute("""

            INSERT INTO deteksi
            (
                tanggal,
                jam,
                jumlah,
                status,
                screenshot,
                video
            )

            VALUES (?,?,?,?,?,?)

        """, (

            tanggal,
            jam,
            jumlah,
            status,
            screenshot,
            video

        ))

        self.conn.commit()

    # ==========================================
    # Ambil seluruh data
    # ==========================================
    def semua_data(self):

        self.cursor.execute("""

            SELECT *

            FROM deteksi

            ORDER BY id DESC

        """)

        return self.cursor.fetchall()

    # ==========================================
    # Ambil data terakhir
    # ==========================================
    def data_terakhir(self):

        self.cursor.execute("""

            SELECT *

            FROM deteksi

            ORDER BY id DESC

            LIMIT 1

        """)

        return self.cursor.fetchone()

    # ==========================================
    # Total data
    # ==========================================
    def total_data(self):

        self.cursor.execute("""

            SELECT COUNT(*)

            FROM deteksi

        """)

        return self.cursor.fetchone()[0]

    # ==========================================
    # Jumlah maksimum wajah
    # ==========================================
    def jumlah_maksimum(self):

        self.cursor.execute("""

            SELECT MAX(jumlah)

            FROM deteksi

        """)

        hasil = self.cursor.fetchone()[0]

        return hasil if hasil is not None else 0

    # ==========================================
    # Rata-rata jumlah wajah
    # ==========================================
    def rata_rata(self):

        self.cursor.execute("""

            SELECT AVG(jumlah)

            FROM deteksi

        """)

        hasil = self.cursor.fetchone()[0]

        return round(hasil, 2) if hasil is not None else 0

    # ==========================================
    # Status terbanyak
    # ==========================================
    def status_terbanyak(self):

        self.cursor.execute("""

            SELECT status, COUNT(*)

            FROM deteksi

            GROUP BY status

            ORDER BY COUNT(*) DESC

            LIMIT 1

        """)

        hasil = self.cursor.fetchone()

        if hasil:
            return hasil[0]

        return "-"

    # ==========================================
    # Hapus seluruh data
    # ==========================================
    def hapus_semua(self):

        self.cursor.execute("""

            DELETE FROM deteksi

        """)

        self.conn.commit()

    # ==========================================
    # Tutup database
    # ==========================================
    def tutup(self):

        self.conn.close()

    # Alias
    def close(self):

        self.tutup()