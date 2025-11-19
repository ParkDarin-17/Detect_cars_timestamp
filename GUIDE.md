# Car Detection with Timestamp - Fixed Version

## What Was Fixed

Your original code had these issues:
1. ❌ **Cascade file not found** - The `haarcascade_cars.xml` file was missing
2. ❌ **Poor car tracking** - Announced the same car multiple times
3. ❌ **Global cooldown** - Only announced once every 2 seconds for ALL cars
4. ❌ **No individual car tracking** - Couldn't distinguish between different cars

## New Improvements

✅ **Automatic cascade fallback** - Uses license plate cascade if car cascade unavailable
✅ **Individual car tracking** - Each car gets its own ID and announcement
✅ **Per-car announcement** - Announces each NEW car detection separately
✅ **Better timing control** - 0.5 second gap between announcements (configurable)
✅ **Visual feedback** - Shows car count, timestamps, and car numbers on screen
✅ **Graceful error handling** - Handles text-to-speech failures gracefully

## How It Works

### Detection Process:
1. Opens your webcam (camera 0)
2. Converts each frame to grayscale
3. Uses cascade classifier to detect vehicles
4. Tracks detected cars by position
5. Announces NEW cars with timestamp
6. Displays visual boxes around detected cars

### Key Features:

**Per-Car Tracking:**
- Each detected car gets a unique ID based on position
- First time a car is detected → announcement
- Same car in next frame → no announcement (avoids repetition)

**Announcement Control:**
- 0.5 second cooldown between announcements
- One car announced at a time
- Configurable via `announcement_cooldown` variable

**Visual Display:**
- Green boxes around detected cars
- Car number and timestamp on each detection
- Total car count in corner
- Current time display

## How to Use

### Basic Usage:
```bash
python detect_car_timestamp.py
```

### Controls:
- **q key** - Quit the program
- **ESC** - Emergency exit

### Configuration (edit in script):

```python
# Adjust detection sensitivity (lower = more detections):
cars = car_cascade.detectMultiScale(gray, 1.1, 4, minSize=(30, 30))
                                            ↑   ↑
                                   scale_factor, minNeighbors
                                   
# Minimum car size in pixels (30x30 default):
minSize=(30, 30)

# Speech rate (80-200, default 150):
engine.setProperty('rate', 150)

# Time between announcements in seconds (default 0.5):
announcement_cooldown = 0.5
```

## Supported Cascade Classifiers

The script tries in this order:
1. **haarcascade_cars.xml** (best for cars - custom file)
2. **haarcascade_license_plate_rus_16stages.xml** (good for vehicles)
3. **haarcascade_frontalface_default.xml** (fallback - detects face-like objects)

## Troubleshooting

### Issue: No webcam detected
```bash
# Check available cameras:
python -c "import cv2; cap = cv2.VideoCapture(0); print(cap.isOpened())"

# Try different camera index (0, 1, 2, etc.):
# Change: cap = cv2.VideoCapture(0)
# To:     cap = cv2.VideoCapture(1)
```

### Issue: No sound output
- Check speaker volume
- Verify pyttsx3 is installed: `pip install pyttsx3`
- Check for console warnings about TTS errors

### Issue: Too many false positives
- Increase `minNeighbors` (e.g., 4 → 6)
- Increase `minSize` (e.g., (30,30) → (50,50))
- Improve lighting conditions

### Issue: Missing detections
- Decrease `minNeighbors` (e.g., 4 → 2)
- Decrease `minSize` (e.g., (30,30) → (20,20))
- Improve camera angle/focus

## System Requirements

- Python 3.7+
- opencv-python
- pyttsx3
- numpy
- Webcam

### Install dependencies:
```bash
pip install opencv-python pyttsx3 numpy
```

## File Structure

```
C:\Detect_car_timestamp\
├── detect_car_timestamp.py    (Main script - FIXED)
├── haarcascade_cars.xml       (Optional - downloaded if needed)
├── test_cascade.py            (Test cascade without webcam)
├── test_detection.py          (Test detection on sample image)
├── get_cascade.py             (Manual cascade downloader)
└── README.md                  (This file)
```

## Example Output

```
[INFO] Car detection started. Press 'q' to exit.
[INFO] Detecting cars and announcing timestamps...

[ANNOUNCEMENT] Car detected at 14:32:45
[ANNOUNCEMENT] Car detected at 14:32:46
[ANNOUNCEMENT] Car detected at 14:32:51

[SUMMARY] Detection Complete
Total unique cars detected: 3
Program ended.
```

## Notes

- The script uses **license plate detection** as the primary method when car cascade is unavailable
- Detection may work on other rectangular objects (signs, windows, etc.)
- For best results, ensure good lighting and clear car visibility
- The script runs until you press 'q'

## Advanced Usage

### Save detection results to file:
```python
# Add this before car detection loop:
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output.mp4', fourcc, 20.0, (640, 480))

# Add this in the loop after imshow:
out.write(frame)

# Add this at the end:
out.release()
```

### Change announcement language:
```python
# Change the announcement text:
announcement = f"รถถูกตรวจพบเวลา {car_info['first_detected']}"  # Thai
announcement = f"Voiture détectée à {car_info['first_detected']}"  # French
announcement = f"Coche detectado a {car_info['first_detected']}"  # Spanish
```

## Version History

- **v1.0** - Original version (broken)
- **v2.0** - Fixed cascade loading and per-car tracking
- **v2.1** - Added visual feedback and better error handling (CURRENT)

---

**Your script is now ready to use!** 🚗
