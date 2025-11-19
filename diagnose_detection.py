"""
DIAGNOSTIC TOOL - Why is car detection not working?
"""
import cv2
import os
import numpy as np

print("=" * 70)
print("CAR DETECTION DIAGNOSTICS")
print("=" * 70)

# CHECK 1: Cascade classifier
print("\n1️⃣  CHECKING CASCADE CLASSIFIER...")
cascade_path = cv2.data.haarcascades + "haarcascade_license_plate_rus_16stages.xml"
car_cascade = cv2.CascadeClassifier(cascade_path)

if car_cascade.empty():
    print("   ❌ CASCADE FAILED TO LOAD")
    print(f"   Path: {cascade_path}")
else:
    print("   ✅ CASCADE LOADED SUCCESSFULLY")
    print(f"   Path: {cascade_path}")

# CHECK 2: Camera
print("\n2️⃣  CHECKING CAMERA...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("   ❌ CAMERA NOT ACCESSIBLE")
    print("   Try:")
    print("   - Check if camera is connected")
    print("   - Check if another app is using it")
    print("   - Try camera index 1 or 2")
else:
    print("   ✅ CAMERA ACCESSIBLE")
    ret, frame = cap.read()
    if ret:
        print(f"   ✅ CAMERA READING FRAMES")
        print(f"   Frame size: {frame.shape}")
    else:
        print("   ❌ CAMERA NOT READING FRAMES")

# CHECK 3: Detection sensitivity
print("\n3️⃣  CHECKING DETECTION PARAMETERS...")
print("   Current settings in detect_car_timestamp.py:")
print("   • scale_factor = 1.1")
print("   • min_neighbors = 4")
print("   • minSize = (30, 30)")
print("")
print("   If no detections, try these:")
print("   • scale_factor = 1.05 (more detections, slower)")
print("   • min_neighbors = 2 (less strict)")
print("   • minSize = (20, 20) (detect smaller objects)")
print("")
print("   If too many false positives, try:")
print("   • scale_factor = 1.3 (fewer detections, faster)")
print("   • min_neighbors = 6 (more strict)")
print("   • minSize = (50, 50) (only large objects)")

# CHECK 4: Test detection on real camera frame
print("\n4️⃣  TESTING DETECTION ON REAL CAMERA FRAME...")

if cap.isOpened():
    ret, frame = cap.read()
    if ret:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Try current settings
        print("\n   Testing with CURRENT settings (1.1, 4, 30x30)...")
        detections = car_cascade.detectMultiScale(gray, 1.1, 4, minSize=(30, 30))
        print(f"   Found: {len(detections)} objects")
        
        # Try loose detection
        print("\n   Testing with LOOSE settings (1.05, 2, 20x20)...")
        detections_loose = car_cascade.detectMultiScale(gray, 1.05, 2, minSize=(20, 20))
        print(f"   Found: {len(detections_loose)} objects")
        
        # Try strict detection
        print("\n   Testing with STRICT settings (1.2, 6, 50x50)...")
        detections_strict = car_cascade.detectMultiScale(gray, 1.2, 6, minSize=(50, 50))
        print(f"   Found: {len(detections_strict)} objects")
        
        if len(detections) == 0 and len(detections_loose) == 0 and len(detections_strict) == 0:
            print("\n   ⚠️  NO DETECTIONS WITH ANY SETTINGS")
            print("\n   Possible causes:")
            print("   1. No cars/rectangles in camera view")
            print("   2. Poor lighting conditions")
            print("   3. Objects too far from camera")
            print("   4. Camera angle not optimal")
            print("\n   Solutions:")
            print("   1. Point camera at cars directly")
            print("   2. Improve lighting")
            print("   3. Move closer to objects")
            print("   4. Adjust camera angle")
        else:
            print(f"\n   ✅ DETECTION WORKING with at least one setting!")
            if len(detections_loose) > 0:
                print(f"   Use LOOSE settings: scale_factor=1.05, min_neighbors=2, minSize=(20,20)")
            elif len(detections_strict) > 0:
                print(f"   Use STRICT settings: scale_factor=1.2, min_neighbors=6, minSize=(50,50)")
    else:
        print("   ❌ Cannot read frames from camera")
else:
    print("   ⚠️  Camera not available for testing")

cap.release()

# CHECK 5: Lighting
print("\n5️⃣  LIGHTING RECOMMENDATIONS...")
print("   Car detection works best with:")
print("   • ✅ Good natural or artificial lighting")
print("   • ✅ High contrast between cars and background")
print("   • ✅ Clear camera view")
print("   • ✅ Minimum 50cm (20 inches) distance")
print("")
print("   Avoid:")
print("   • ❌ Very dark or backlit conditions")
print("   • ❌ Glare or reflections")
print("   • ❌ Blurry camera")
print("   • ❌ Too close or too far")

# CHECK 6: Common issues
print("\n6️⃣  COMMON ISSUES & SOLUTIONS...")
print("")
print("   Issue: No detection at all")
print("   Solutions:")
print("   1. Check if camera is actually connected (try another app)")
print("   2. Point at cars directly")
print("   3. Improve lighting")
print("   4. Try with 'test_detection.py' first")
print("")
print("   Issue: Detection but no announcements")
print("   Solutions:")
print("   1. Check speaker volume")
print("   2. Reinstall pyttsx3: pip install --upgrade pyttsx3")
print("   3. Check console output for text-to-speech errors")
print("")
print("   Issue: False positives (boxes around non-cars)")
print("   Solutions:")
print("   1. Increase min_neighbors (4 → 6)")
print("   2. Increase minSize (30 → 50)")
print("   3. Increase scale_factor (1.1 → 1.2)")
print("")
print("   Issue: Missing cars (not detecting actual cars)")
print("   Solutions:")
print("   1. Decrease min_neighbors (4 → 2)")
print("   2. Decrease minSize (30 → 20)")
print("   3. Decrease scale_factor (1.1 → 1.05)")

print("\n" + "=" * 70)
print("NEXT STEPS:")
print("=" * 70)
print("")
print("1. Check if any of the above identified issues match your problem")
print("2. Try the suggested solutions")
print("3. Edit detect_car_timestamp.py line 109 to change parameters")
print("4. Run: python detect_car_timestamp.py")
print("5. If still no detection, share which checks FAILED")
print("")
print("=" * 70)
