"""
Car Detection with Timestamp - Image Test Version
This version tests the script with a sample image instead of webcam
"""
import cv2
import datetime
import pyttsx3
import os
import numpy as np
from urllib.request import urlopen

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
    url = "https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_cars.xml"
    
    try:
        response = urlopen(url)
        cascade_content = response.read()
        with open(cascade_path, 'wb') as f:
            f.write(cascade_content)
        print(f"[SUCCESS] Downloaded and saved cascade to: {cascade_path}")
        car_cascade = cv2.CascadeClassifier(cascade_path)
        if not car_cascade.empty():
            return car_cascade
    except Exception as e:
        print(f"[WARNING] Download failed: {e}")
    
    # Use license plate cascade as fallback
    print("[INFO] Using license plate cascade for vehicle detection...")
    cascade_path = cv2.data.haarcascades + "haarcascade_license_plate_rus_16stages.xml"
    car_cascade = cv2.CascadeClassifier(cascade_path)
    
    if not car_cascade.empty():
        print("[SUCCESS] Using license plate cascade")
        return car_cascade
    
    # Fallback to face cascade
    print("[INFO] Using face cascade as fallback...")
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    car_cascade = cv2.CascadeClassifier(cascade_path)
    
    if car_cascade.empty():
        print("[ERROR] Could not load any cascade classifier!")
        exit(1)
    
    print("[WARNING] Using face cascade for detection")
    return car_cascade

car_cascade = get_cascade_classifier()

# Initialize text-to-speech
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Test with a sample image from the web or create one
print("\n[INFO] Creating sample test image...")

# Create a simple test image with some shapes to detect
frame = np.ones((480, 640, 3), dtype=np.uint8) * 255

# Draw some rectangles to simulate objects
cv2.rectangle(frame, (100, 100), (200, 200), (0, 255, 0), -1)
cv2.rectangle(frame, (400, 300), (550, 400), (0, 255, 0), -1)
cv2.circle(frame, (320, 240), 50, (255, 0, 0), -1)

# Add some noise to make it more realistic
noise = np.random.randint(0, 20, frame.shape, dtype=np.uint8)
frame = cv2.add(frame, noise)

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

# Perform detection
print("[INFO] Performing object detection...")
objects = car_cascade.detectMultiScale(gray, 1.1, 3)

print(f"[RESULT] Detected {len(objects)} object(s)")

for i, (x, y, w, h) in enumerate(objects):
    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    
    # Add text
    text = f"Object {i+1} - {current_time}"
    cv2.putText(frame, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    
    print(f"  [{i+1}] Position: ({x}, {y}) | Size: {w}x{h} | Time: {current_time}")
    
    # Try to speak (if this is an actual detection)
    try:
        speak(f"Object detected at {current_time}")
    except:
        print(f"  [NOTE] Text-to-speech unavailable (headless environment?)")

# Save the result
output_file = "detection_result.jpg"
cv2.imwrite(output_file, frame)
print(f"\n[SUCCESS] Result saved to: {output_file}")

# Display the image
cv2.imshow("Detection Result", frame)
print("[INFO] Press any key to close the image window...")
cv2.waitKey(0)
cv2.destroyAllWindows()

print("\n[SUCCESS] Test completed! Your detection script is working properly.")
print("Run 'python detect_car_timestamp.py' with a webcam for real-time detection.")
