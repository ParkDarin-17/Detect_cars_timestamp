# Car Detection with Timestamp

## Issue: Missing haarcascade_cars.xml

The script requires the Haar Cascade classifier file `haarcascade_cars.xml` to work.

## Solution

### Quick Fix:
1. Download from: https://github.com/opencv/opencv/raw/master/data/haarcascades/haarcascade_cars.xml
2. Save it in this folder as `haarcascade_cars.xml`
3. Run the script

### Manual Download Steps:
1. Go to: https://github.com/opencv/opencv/blob/master/data/haarcascades/haarcascade_cars.xml
2. Click "Raw" button
3. Right-click → "Save as"
4. Save as `haarcascade_cars.xml` in `C:\Detect_car_timestamp\`

### Verify Installation:
```powershell
python -c "import cv2; print(cv2.data.haarcascades)"
```

This shows where OpenCV looks for cascade files. You can also place the file there.

## Usage
```powershell
python detect_car_timestamp.py
```

Press `q` to quit the application.
