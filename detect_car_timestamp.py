import cv2
import datetime
import pyttsx3
import os
import numpy as np
from urllib.request import urlopen

# Function to download cascade from working source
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
        exit(1)
    
    print("[WARNING] Using face cascade. Results may not be accurate for cars.")
    return car_cascade

car_cascade = get_cascade_classifier()

# เปิดเว็บแคม
cap = cv2.VideoCapture(0)

# ตัวอ่านเสียง
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # ความเร็วการพูด

def speak(text):
    """ฟังก์ชันสำหรับอ่านข้อความออกเสียง"""
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"[WARNING] Text-to-speech error: {e}")

# ตัวแปรเพื่อติดตามรถที่ตรวจพบแล้ว
detected_cars = {}  # {car_id: {'last_detected_time': timestamp, 'announced': bool}}
car_counter = 0
last_announcement_time = 0
announcement_cooldown = 0.5  # ความหน่วงระหว่างการประกาศ (วินาที)

print("[INFO] Car detection started. Press 'q' to exit.")
print("[INFO] Detecting cars and announcing timestamps...\n")

while True:
    ret, frame = cap.read()
    if not ret:
        print("[ERROR] Failed to read frame from camera")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    current_time = datetime.datetime.now()
    current_time_str = current_time.strftime("%H:%M:%S")
    current_tick = cv2.getTickCount()
    current_tick_seconds = current_tick / cv2.getTickFrequency()

    # ตรวจจับรถยนต์
    cars = car_cascade.detectMultiScale(gray, 1.1, 4, minSize=(30, 30))

    # อัปเดตสถานะของรถที่ตรวจพบ
    detected_this_frame = set()
    
    for idx, (x, y, w, h) in enumerate(cars):
        # สร้าง ID สำหรับรถนี้ตามตำแหน่ง
        car_id = f"{x}_{y}_{w}_{h}"
        detected_this_frame.add(car_id)
        
        # วาดกรอบรอบรถ
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        
        # แสดงหมายเลขรถและเวลา
        text = f"Car #{idx+1} - {current_time_str}"
        cv2.putText(frame, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
        # ตรวจสอบว่าเป็นรถใหม่หรือรถเดิม
        if car_id not in detected_cars:
            detected_cars[car_id] = {
                'first_detected': current_time_str,
                'announced': False,
                'last_seen': current_tick_seconds
            }
        else:
            detected_cars[car_id]['last_seen'] = current_tick_seconds
    
    # ประกาศรถใหม่ที่ตรวจพบ
    time_since_last_announcement = current_tick_seconds - last_announcement_time
    
    for car_id, car_info in detected_cars.items():
        if not car_info['announced'] and time_since_last_announcement > announcement_cooldown:
            # ประกาศรถใหม่
            car_count = len([c for c in detected_cars.values() if c['announced']])
            announcement = f"Car detected at {car_info['first_detected']}"
            print(f"[ANNOUNCEMENT] {announcement}")
            speak(announcement)
            car_info['announced'] = True
            last_announcement_time = current_tick_seconds
            break  # ประกาศทีละคน

    # แสดงจำนวนรถทั้งหมด
    total_cars = len(cars)
    cv2.putText(frame, f"Total Cars: {total_cars}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"Time: {current_time_str}", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Car Detection with Timestamp", frame)

    # ออกจากโปรแกรมเมื่อกด 'q'
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        print("\n[INFO] Exiting...")
        break

# ปิดทรัพยากร
cap.release()
cv2.destroyAllWindows()

# สรุปผลการตรวจจับ
print("\n[SUMMARY] Detection Complete")
print(f"Total unique cars detected: {len([c for c in detected_cars.values() if c['announced']])}")
print("Program ended.")
