"""
CONFIGURATION FILE for detect_car_timestamp.py
Edit these values to customize behavior without modifying the main script
"""

# ============================================================================
# CAMERA SETTINGS
# ============================================================================
CAMERA_INDEX = 0  # Webcam index (0 = default, try 1 or 2 if not working)

# ============================================================================
# DETECTION SETTINGS (adjust these for better accuracy)
# ============================================================================

# Scale factor: How much the image size is reduced at each stage
# Higher values (1.3-1.4) = faster but fewer detections
# Lower values (1.05-1.1) = slower but more detections
SCALE_FACTOR = 1.1

# Minimum neighbors: How many neighbors each candidate rectangle should have
# Higher values (6-10) = fewer false positives but may miss some cars
# Lower values (1-3) = more detections but may include false positives
MIN_NEIGHBORS = 4

# Minimum object size (width, height in pixels)
# Larger values = ignores small objects, faster processing
# Smaller values = detects everything, slower processing
MIN_SIZE = (30, 30)

# ============================================================================
# AUDIO/VOICE SETTINGS
# ============================================================================

# Speech rate (words per minute)
# Range: 50-200 (default 150)
# Lower = slower/clearer, Higher = faster
SPEECH_RATE = 150

# Text to announce for each car detection
# You can customize this for different languages
ANNOUNCEMENT_TEMPLATE = "Car detected at {time}"

# Cooldown between announcements in seconds (prevents too many sounds)
ANNOUNCEMENT_COOLDOWN = 0.5

# ============================================================================
# DISPLAY SETTINGS
# ============================================================================

# Window title
WINDOW_TITLE = "Car Detection with Timestamp"

# Color for detection boxes (BGR format)
# Green = (0, 255, 0)
# Red = (0, 0, 255)
# Blue = (255, 0, 0)
BOX_COLOR = (0, 255, 0)

# Thickness of detection boxes (pixels)
BOX_THICKNESS = 2

# Font size for text display
FONT_SCALE = 0.5

# Show console output
SHOW_CONSOLE_MESSAGES = True

# ============================================================================
# CASCADE CLASSIFIER SETTINGS
# ============================================================================

# Path to cascade file (if you downloaded it manually)
# Leave empty to use default location
CUSTOM_CASCADE_PATH = ""

# Try to download cascade if not found (requires internet)
AUTO_DOWNLOAD_CASCADE = True

# ============================================================================
# ADVANCED SETTINGS
# ============================================================================

# Maximum number of cars to track simultaneously
MAX_CARS_TRACK = 100

# Time to consider a car as "same car" if not detected (seconds)
CAR_PERSISTENCE_TIME = 5.0

# Save detection video (requires more disk space)
SAVE_VIDEO = False
VIDEO_OUTPUT_PATH = "detection_output.mp4"

# ============================================================================
# USAGE EXAMPLES
# ============================================================================

"""
EXAMPLE 1: Strict detection (fewer false positives)
    SCALE_FACTOR = 1.2
    MIN_NEIGHBORS = 8
    MIN_SIZE = (50, 50)
    ANNOUNCEMENT_COOLDOWN = 1.0

EXAMPLE 2: Loose detection (catches all cars)
    SCALE_FACTOR = 1.05
    MIN_NEIGHBORS = 2
    MIN_SIZE = (20, 20)
    ANNOUNCEMENT_COOLDOWN = 0.3

EXAMPLE 3: Fast processing (lower quality)
    SCALE_FACTOR = 1.4
    MIN_NEIGHBORS = 3
    MIN_SIZE = (60, 60)

EXAMPLE 4: High quality (slower processing)
    SCALE_FACTOR = 1.05
    MIN_NEIGHBORS = 6
    MIN_SIZE = (20, 20)

EXAMPLE 5: Different language (Spanish)
    ANNOUNCEMENT_TEMPLATE = "Automóvil detectado a las {time}"

EXAMPLE 6: Different language (French)
    ANNOUNCEMENT_TEMPLATE = "Voiture détectée à {time}"

EXAMPLE 7: Different language (Thai)
    ANNOUNCEMENT_TEMPLATE = "รถถูกตรวจพบเวลา {time}"
"""

# ============================================================================
# TO USE THESE SETTINGS:
# 1. Import in main script: from config import *
# 2. Use in code: cars = car_cascade.detectMultiScale(gray, SCALE_FACTOR, MIN_NEIGHBORS, minSize=MIN_SIZE)
# ============================================================================
