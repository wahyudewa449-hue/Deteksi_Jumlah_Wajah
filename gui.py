import customtkinter as ctk
from PIL import Image, ImageTk
import cv2
import time
import subprocess

from export_excel import export_excel
from export_pdf import export_pdf

from tkinter import messagebox

import subprocess
import sys
import os

import config
import utils

from camera import Camera
from detector import FaceDetector
from database import Database
from logger import Logger
from screenshot import Screenshot
from recorder import Recorder
import warnings

# ==========================================
# Tema GUI
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
warnings.filterwarnings(
    "ignore",
    message="CTkLabel Warning: Given image is not CTkImage*"
)

# ==========================================
# Class Aplikasi
# ==========================================

class FaceDetectionApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        # ==========================================
        # Window
        # ==========================================

        self.title(
            "Sistem Monitoring Jumlah Wajah v1.0"
    )

        self.geometry("1280x760")

        self.minsize(1200, 720)

        # ==========================================
        # Persiapan Folder
        # ==========================================

        utils.buat_folder()

        # ==========================================
        # Modul
        # ==========================================

        self.camera = None

        self.detector = None

        self.database = Database()

        self.logger = Logger()

        self.screenshot = Screenshot()

        self.recorder = None

        # ==========================================
        # Status
        # ==========================================

        self.camera_running = False

        self.jumlah_wajah = 0

        self.jumlah_sebelumnya = -1

        self.last_detected_count = 0

        self.same_count_frames = 0

        self.required_same_frames = 5

        self.jumlah_maksimum = 0

        self.status = "NORMAL"

        self.fps = 0

        self.prev_time = time.time()

        # ==========================================
        # Layout
        # ==========================================

        self.create_layout()

        # ==========================================
        # Event saat Window ditutup
        # ==========================================

        self.protocol(
            "WM_DELETE_WINDOW",
            self.close
        )

        # ==========================================
    # Layout Utama
    # ==========================================

    def create_layout(self):

        # --------------------------------------
        # Sidebar
        # --------------------------------------

        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        # --------------------------------------
        # Frame Utama
        # --------------------------------------

        self.main_frame = ctk.CTkFrame(
            self,
            corner_radius=10
        )

        self.main_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        # --------------------------------------
        # Membuat Komponen
        # --------------------------------------

        self.create_sidebar()

        self.create_camera()

        self.create_info()

        # ==========================================
    # Sidebar
    # ==========================================

    def create_sidebar(self):

        self.title_label = ctk.CTkLabel(
            self.sidebar,
            text="👤\nFace Detection",
            font=("Arial", 22, "bold")
        )

        self.title_label.pack(
             pady=(20,30)
        )

        # Judul
        self.sidebar_title = ctk.CTkLabel(
            self.sidebar,
            text="MENU",
            font=("Arial", 24, "bold")
        )

        self.sidebar_title.pack(
            pady=(20, 30)
        )

        self.footer = ctk.CTkLabel(
            self.sidebar,
            text="Version 1.0\n© 2026",
            font=("Arial",12)
        )

        self.footer.pack(
            side="bottom",
            pady=20
        )

        # ==========================================
        # Tombol Mulai Kamera
        # ==========================================

        self.btn_start = ctk.CTkButton(
            self.sidebar,
            text="▶ Mulai Kamera",
            height=40,
            command=self.start_camera
        )

        self.btn_start.pack(
            fill="x",
            padx=15,
            pady=6
        )

        # ==========================================
        # Tombol Stop Kamera
        # ==========================================

        self.btn_stop = ctk.CTkButton(
            self.sidebar,
            text="⏹ Stop Kamera",
            height=40,
            command=self.stop_camera,
            state="disabled"
        )

        self.btn_stop.pack(
            fill="x",
            padx=15,
            pady=6
        )

        # ==========================================
        # Screenshot
        # ==========================================

        self.btn_screenshot = ctk.CTkButton(
            self.sidebar,
            text="📸 Screenshot",
            height=40,
            command=self.manual_screenshot
        )

        self.btn_screenshot.pack(
            fill="x",
            padx=15,
            pady=6
        )

        # ==========================================
        # Report
        # ==========================================

        self.btn_report = ctk.CTkButton(
            self.sidebar,
            text="📊 Report",
            height=40,
            command=self.open_report
        )

        self.btn_report.pack(
            fill="x",
            padx=15,
            pady=6
        )

        # ==========================================
        # Export Excel
        # ==========================================

        self.btn_excel = ctk.CTkButton(
            self.sidebar,
            text="📗 Export Excel",
            height=40,
            command=self.export_excel
        )

        self.btn_excel.pack(
            fill="x",
            padx=15,
            pady=6
        )

        # ==========================================
        # Export PDF
        # ==========================================

        self.btn_pdf = ctk.CTkButton(
            self.sidebar,
            text="📄 Export PDF",
            height=40,
            command=self.export_pdf
        )

        self.btn_pdf.pack(
            fill="x",
            padx=15,
            pady=6
        )

        # Spacer agar tombol keluar berada di bawah
        self.spacer = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        self.spacer.pack(
            expand=True,
            fill="both"
        )

        # ==========================================
        # Tombol Keluar
        # ==========================================

        self.btn_exit = ctk.CTkButton(
            self.sidebar,
            text="❌ Keluar",
            height=40,
            fg_color="#C62828",
            hover_color="#B71C1C",
            command=self.close
        )

        self.btn_exit.pack(
            fill="x",
            padx=15,
            pady=20
        )

        # ==========================================
    # Area Kamera
    # ==========================================

    def create_camera(self):

        # Judul
        self.title_label = ctk.CTkLabel(
            self.main_frame,
            text="SISTEM MONITORING JUMLAH WAJAH",
            font=("Arial", 28, "bold")
        )

        self.title_label.pack(
            pady=(10, 10)
        )

        self.camera_title = ctk.CTkLabel(
            self.main_frame,
            text="LIVE CAMERA",
            font=("Arial",22,"bold")
        )

        self.camera_title.pack(
            pady=(5,5)
        )

        # Frame kamera
        self.camera_frame = ctk.CTkFrame(
            self.main_frame,
            width=820,
            height=400,
            corner_radius=12
        )

        self.camera_frame.pack(
            padx=20,
            pady=5
        )

        # Ukuran tetap
        self.camera_frame.pack_propagate(False)

        # Label untuk menampilkan video
        self.camera_label = ctk.CTkLabel(
            self.camera_frame,
            text="KAMERA BELUM DIJALANKAN",
            font=("Arial", 24)
        )

        self.camera_label.pack(
            expand=True,
            fill="both"
        )


    # ==========================================
    # Panel Informasi
    # ==========================================

    def create_info(self):

        self.info_frame = ctk.CTkFrame(
            self.main_frame,
            corner_radius=10
        )

        self.info_frame.pack(
            fill="x",
            padx=20,
            pady=(10, 20)
        )

        self.info_frame.configure(
             height=100
        )

        self.info_frame.pack_propagate(False)

        # Jumlah wajah
        self.lbl_jumlah = ctk.CTkLabel(
            self.info_frame,
            text="Jumlah Wajah : 0",
            font=("Arial", 18, "bold")
        )

        self.lbl_jumlah.grid(
            row=0,
            column=0,
            padx=20,
            pady=10,
            sticky="w"
        )

        # Status
        self.lbl_status = ctk.CTkLabel(
            self.info_frame,
            text="Status : NORMAL",
            font=("Arial", 18, "bold")
        )

        self.lbl_status.grid(
            row=0,
            column=1,
            padx=20,
            pady=10,
            sticky="w"
        )

        # ==========================================
# Indikator Kamera
# ==========================================

        self.lbl_camera = ctk.CTkLabel(
            self.info_frame,
            text="🔴 Kamera OFF",
            font=("Arial", 18, "bold"),
            text_color="red"
        )

        self.lbl_camera.grid(
            row=0,
            column=3,
            padx=20,
            pady=10,
            sticky="w"
        )

        # FPS
        self.lbl_fps = ctk.CTkLabel(
            self.info_frame,
            text="FPS : 0",
            font=("Arial", 18, "bold")
        )

        self.lbl_fps.grid(
            row=0,
            column=2,
            padx=20,
            pady=10,
            sticky="w"
        )

        # Tanggal
        self.lbl_tanggal = ctk.CTkLabel(
            self.info_frame,
            text="Tanggal : -",
            font=("Arial", 16)
        )

        self.lbl_tanggal.grid(
            row=1,
            column=0,
            padx=20,
            pady=(0, 15),
            sticky="w"
        )

        # Jam
        self.lbl_jam = ctk.CTkLabel(
            self.info_frame,
            text="Jam : -",
            font=("Arial", 16)
        )

        self.lbl_jam.grid(
            row=1,
            column=1,
            padx=20,
            pady=(0, 15),
            sticky="w"
        )

        # Maksimum wajah
        self.lbl_maksimum = ctk.CTkLabel(
            self.info_frame,
            text="Maksimum : 0",
            font=("Arial", 16)
        )

        self.lbl_maksimum.grid(
            row=1,
            column=2,
            padx=20,
            pady=(0, 15),
            sticky="w"
        )

        # ==========================================
# Atur agar semua kolom memiliki ruang
# ==========================================

        for i in range(4):
            self.info_frame.grid_columnconfigure(
                i,
                weight=1
            )

        # ==========================================
    # Mulai Kamera
    # ==========================================

    def start_camera(self):

        if self.camera_running:
            return

        try:

            self.camera = Camera()

            self.detector = FaceDetector()

            self.recorder = Recorder()

            self.camera_running = True

            self.lbl_camera.configure(
                text="🟢 Kamera ON",
                text_color="green"
            )

            # Ubah status tombol
            self.btn_start.configure(state="disabled")
            self.btn_stop.configure(state="normal")

            print("Kamera berhasil dijalankan.")

            self.update_frame()

        except Exception as e:

            messagebox.showerror(
                "Kesalahan",
                f"Gagal membuka kamera.\n\n{e}"
    )

            print("Gagal membuka kamera :", e)


    # ==========================================
    # Stop Kamera
    # ==========================================

    def stop_camera(self):

        if not self.camera_running:
            return

        self.camera_running = False

        self.lbl_camera.configure(
            text="🔴 Kamera OFF",
            text_color="red"
        )

        if self.camera is not None:
            self.camera.release()
            self.camera = None

        if self.recorder is not None:
            self.recorder.release()
            self.recorder = None

        self.camera_label.configure(
            image=None,
            text="KAMERA BERHENTI"
        )

        self.btn_start.configure(state="normal")
        self.btn_stop.configure(state="disabled")

        print("Kamera dihentikan.")

        # ==========================================
    # Update Frame
    # ==========================================

    def update_frame(self):

        if not self.camera_running:
            return

        ret, frame = self.camera.read()

        if not ret:
            self.after(10, self.update_frame)
            return

    # ==========================================
    # Deteksi Wajah
    # ==========================================

        wajah = self.detector.detect(frame)

        self.jumlah_wajah = len(wajah)

        # ==========================================
# Stabilisasi Jumlah Wajah
# ==========================================

        if self.jumlah_wajah == self.last_detected_count:

           self.same_count_frames += 1

        else:

            self.last_detected_count = self.jumlah_wajah
            self.same_count_frames = 1

    # ==========================================
    # Gambar Kotak Wajah
    # ==========================================

        for (x, y, w, h) in wajah:

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                config.BOX_COLOR,
                config.BOX_THICKNESS
        )
            
        # ==========================================
# Rekam Video
# ==========================================

        if self.recorder is not None:
            self.recorder.write(frame)

    # ==========================================
    # Status
    # ==========================================

        if self.jumlah_wajah <= config.NORMAL_LIMIT:

           self.status = "NORMAL"

        elif self.jumlah_wajah <= config.WARNING_LIMIT:

            self.status = "WARNING"

        else:

          self.status = "DANGER"

        # ==========================================
# Jika jumlah wajah berubah
# ==========================================

        if (
           self.same_count_frames >= self.required_same_frames
           and
           self.jumlah_wajah != self.jumlah_sebelumnya
):
            self.jumlah_sebelumnya = self.jumlah_wajah

            print(
                f"Jumlah wajah berubah menjadi {self.jumlah_wajah} ({self.status})"
    )

    # --------------------------------------
    # Screenshot
    # --------------------------------------

            file_screenshot = self.screenshot.simpan(frame)

    # --------------------------------------
    # Video
    # --------------------------------------

            file_video = ""

            if self.recorder is not None:

                file_video = self.recorder.nama_file

    # --------------------------------------
    # Simpan Database
    # --------------------------------------

            self.database.simpan(
                self.jumlah_wajah,
                self.status,
                file_screenshot,
                file_video
    )

    # --------------------------------------
    # Logger
    # --------------------------------------

            self.logger.write(
                f"Jumlah wajah = {self.jumlah_wajah} | Status = {self.status}"
    )

    # ==========================================
    # Maksimum
    # ==========================================

        if self.jumlah_wajah > self.jumlah_maksimum:

           self.jumlah_maksimum = self.jumlah_wajah

    # ==========================================
    # FPS
    # ==========================================

        current_time = time.time()

        self.fps = 1 / (current_time - self.prev_time)

        self.prev_time = current_time

    # ==========================================
    # Update Informasi
    # ==========================================

        self.update_info()

    # ==========================================
    # Tampilkan Video
    # ==========================================

        frame_rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
    )

        image = Image.fromarray(frame_rgb)

        image = image.resize((800, 450))

        photo = ImageTk.PhotoImage(image)

        self.camera_label.configure(
            image=photo,
            text=""
    )

        self.camera_label.image = photo

        self.after(
            10,
            self.update_frame
    )
        
    def update_info(self):

        import datetime

        sekarang = datetime.datetime.now()

        if self.status == "NORMAL":
            warna_jumlah = "green"

        elif self.status == "WARNING":
            warna_jumlah = "orange"

        else:
            warna_jumlah = "red"

        self.lbl_jumlah.configure(
            text=f"Jumlah Wajah : {self.jumlah_wajah}",
            text_color=warna_jumlah
        )

        if self.status == "NORMAL":

            warna = "green"

        elif self.status == "WARNING":

              warna = "orange"

        else:

              warna = "red"

        self.lbl_status.configure(
            text=f"Status : {self.status}",
            text_color=warna
    )

        self.lbl_fps.configure(
            text=f"FPS : {self.fps:.2f}"
    )

        self.lbl_tanggal.configure(
            text="Tanggal : " + sekarang.strftime("%d-%m-%Y")
    )

        self.lbl_jam.configure(
            text="Jam : " + sekarang.strftime("%H:%M:%S")
    )

        self.lbl_maksimum.configure(
            text=f"Maksimum : {self.jumlah_maksimum}"
    )
        
        if self.camera_running:

            self.lbl_camera.configure(
                text="🟢 Kamera ON",
                text_color="green"
            )

        else:

             self.lbl_camera.configure(
                 text="🔴 Kamera OFF",
                 text_color="red"
            )
        
    

        # ==========================================
    # Screenshot Manual
    # ==========================================

    def manual_screenshot(self):

        if not self.camera_running:

            messagebox.showwarning(
                "Peringatan",
                "Kamera belum dijalankan."
        )

            return

        ret, frame = self.camera.read()

        if not ret:

            messagebox.showerror(
                "Kesalahan",
                "Frame kamera tidak tersedia."
        )

            return

        nama_file = self.screenshot.simpan(frame)

        messagebox.showinfo(
            "Berhasil",
            f"Screenshot berhasil disimpan.\n\n{nama_file}"
    )

    # ==========================================
    # Report
    # ==========================================

    def open_report(self):

        subprocess.Popen(
            [sys.executable, "report.py"]
    )

        messagebox.showinfo(
            "Report",
            "Laporan berhasil dibuka."
    )

    # ==========================================
    # Export Excel
    # ==========================================

    def export_excel(self):

        try:

            export_excel()



            messagebox.showinfo(
                "Export Excel",
                "Laporan Excel berhasil dibuat."
        )

        except Exception as e:

            messagebox.showerror(
                "Error",
                 str(e)
        )

    # ==========================================
    # Export PDF
    # ==========================================

    def export_pdf(self):

        try:

            export_pdf()

            messagebox.showinfo(
                "Export PDF",
                "Laporan PDF berhasil dibuat."
        )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
        )

    # ==========================================
    # Tutup Aplikasi
    # ==========================================

    def close(self):

        jawab = messagebox.askyesno(
            "Konfirmasi",
            "Apakah Anda yakin ingin keluar?"
    )

        if not jawab:
            return

        if self.camera_running:

            self.stop_camera()

        try:
            self.database.tutup()
        except:
            pass

        self.destroy()

if __name__ == "__main__":

    app = FaceDetectionApp()

    app.mainloop()