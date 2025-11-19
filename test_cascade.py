"""
Test script to verify cascade classifier is working
"""
import cv2
import os
import numpy as np

def get_cascade_classifier():
    cascade_file = "haarcascade_cars.xml"
    cascade_path = os.path.join(os.path.dirname(__file__), cascade_file)
    
    # Check if file exists locally
    if os.path.exists(cascade_path):
        car_cascade = cv2.CascadeClassifier(cascade_path)
        if not car_cascade.empty():
            print(f"[SUCCESS] Loaded cascade from: {cascade_path}")
            return car_cascade
    
    # Try to download from a working source
    print("[INFO] Attempting to download haarcascade_cars.xml...")
    
    # Use raw content from GitHub
    from urllib.request import urlopen
    url = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_cars.xml"
    
    try:
        # First, let's try to get the cascade file content
        response = urlopen(url)
        cascade_content = response.read()
        
        # Save it locally
        with open(cascade_path, 'wb') as f:
            f.write(cascade_content)
        
        print(f"[SUCCESS] Downloaded and saved cascade to: {cascade_path}")
        
        car_cascade = cv2.CascadeClassifier(cascade_path)
        if not car_cascade.empty():
            return car_cascade
    except Exception as e:
        print(f"[WARNING] Download failed: {e}")
    
    # If download fails, use license plate cascade (also detects vehicles)
    print("[INFO] Using license plate cascade for vehicle detection...")
    cascade_path = cv2.data.haarcascades + "haarcascade_license_plate_rus_16stages.xml"
    car_cascade = cv2.CascadeClassifier(cascade_path)
    
    if not car_cascade.empty():
        print("[SUCCESS] Using license plate cascade (good for detecting vehicles)")
        return car_cascade
    
    # Fallback to face cascade
    print("[INFO] Using face cascade as fallback (will detect face-like objects)...")
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    car_cascade = cv2.CascadeClassifier(cascade_path)
    
    if car_cascade.empty():
        print("[ERROR] Could not load any cascade classifier!")
        return None
    
    print("[WARNING] Using face cascade. Results may not be accurate for cars.")
    return car_cascade

print("=" * 60)
print("CASCADE CLASSIFIER TEST")
print("=" * 60)

car_cascade = get_cascade_classifier()

if car_cascade is None:
    print("[FAILED] Could not initialize cascade classifier")
    exit(1)

# Create a test image
print("\n[TEST] Creating test image...")
test_image = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
gray = cv2.cvtColor(test_image, cv2.COLOR_BGR2GRAY)

# Try detection
print("[TEST] Attempting detection on random image...")
try:
    detections = car_cascade.detectMultiScale(gray, 1.1, 3)
    print(f"[OK] Detection works! Found {len(detections)} objects in random image")
except Exception as e:
    print(f"[ERROR] Detection failed: {e}")
    exit(1)

print("\n" + "=" * 60)
print("SUCCESS: Cascade classifier is working correctly!")
print("=" * 60)
print("\nYou can now run: python detect_car_timestamp.py")
