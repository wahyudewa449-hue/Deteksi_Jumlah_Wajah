# ==========================================
# CONFIG SISTEM DETEKSI JUMLAH WAJAH
# ==========================================

# Kamera
CAMERA_INDEX = 0

# Window
WINDOW_NAME = "Sistem Monitoring Jumlah Wajah"

# ===========================
# DETEKSI
# ===========================

SCALE_FACTOR = 1.1
MIN_NEIGHBORS = 5
MIN_SIZE = (30, 30)

# ===========================
# WARNA (BGR)
# ===========================

BOX_COLOR = (0,255,0)

TEXT_COLOR = (0,0,255)

FACE_ID_COLOR = (255,0,0)

INFO_COLOR = (255,255,0)

STATUS_COLOR = (0,255,255)

DATE_COLOR = (0,255,0)

BOX_THICKNESS = 2

FONT = 0

FONT_SCALE = 0.7

FONT_THICKNESS = 2

# ===========================
# STATUS
# ===========================

NORMAL_LIMIT = 3

WARNING_LIMIT = 6

# ===========================
# FOLDER
# ===========================

SCREENSHOT_FOLDER = "Screenshot"

VIDEO_FOLDER = "Video"

LOG_FOLDER = "Log"

REPORT_FOLDER = "Report"

MODEL_FOLDER = "Model"

DATABASE_NAME = "database.db"

# ===========================
# VIDEO
# ===========================

VIDEO_FPS = 20

VIDEO_CODEC = "XVID"