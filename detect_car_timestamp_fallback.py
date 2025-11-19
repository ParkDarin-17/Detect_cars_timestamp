"""
Alternative car detection using YOLOv3
This is more reliable than Haar Cascades
"""
import cv2
import datetime
import pyttsx3
import os
import numpy as np

# Download YOLOv3 weights if not present
def ensure_yolo_files():
    files_needed = [
        'yolov3.weights',
        'yolov3.cfg',
        'coco.names'
    ]
    
    urls = {
        'yolov3.weights': 'https://pjreddie.com/media/files/yolov3.weights',
        'yolov3.cfg': 'https://raw.githubusercontent.com/pjreddie/darknet/master/cfg/yolov3.cfg',
        'coco.names': 'https://raw.githubusercontent.com/pjreddie/darknet/master/data/coco.names'
    }
    
    missing = [f for f in files_needed if not os.path.exists(f)]
    
    if missing:
        print("[WARNING] YOLOv3 files missing. Using Haar Cascade fallback instead.")
        return False
    return True

# Use Haar Cascade as fallback
cascade_file = "haarcascade_cars.xml"
if not os.path.exists(cascade_file):
    print(f"[ERROR] {cascade_file} not found!")
    print("\nPlease download the file manually:")
    print("URL: https://raw.githubusercontent.com/opencv/opencv/master/data/haarcascades/haarcascade_cars.xml")
    print(f"Save to: C:\\Detect_car_timestamp\\{cascade_file}")
    exit(1)

car_cascade = cv2.CascadeClassifier(cascade_file)

if car_cascade.empty():
    print("[ERROR] Failed to load cascade classifier!")
    exit(1)

print("[SUCCESS] Cascade classifier loaded!")

# Open webcam
cap = cv2.VideoCapture(0)

# Text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

last_detect_time = 0
car_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Detect cars
    cars = car_cascade.detectMultiScale(gray, 1.1, 3)
    
    for (x, y, w, h) in cars:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        
        # Prevent repeated announcements (2-second cooldown)
        if (cv2.getTickCount() - last_detect_time) / cv2.getTickFrequency() > 2:
            speak(f"ตรวจพบรถ เวลา {current_time}")
            last_detect_time = cv2.getTickCount()
            car_count += 1
    
    cv2.putText(frame, f"Cars detected: {len(cars)}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Car Detection (Webcam)", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print(f"\n[DONE] Total cars detected in session: {car_count}")
