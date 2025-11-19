"""
Script to download the haarcascade_cars.xml file
"""
import urllib.request
import os
from pathlib import Path

def download_cascade():
    output_path = Path(__file__).parent / "haarcascade_cars.xml"
    
    # Try multiple sources
    urls = [
        "https://github.com/opencv/opencv/raw/refs/heads/master/data/haarcascades/haarcascade_cars.xml",
        "https://github.com/opencv/opencv_contrib/raw/master/modules/face/data/cascades/haarcascade_cars.xml",
    ]
    
    for url in urls:
        try:
            print(f"[TRYING] Downloading from: {url}")
            urllib.request.urlretrieve(url, str(output_path))
            print(f"[SUCCESS] Downloaded to: {output_path}")
            return True
        except Exception as e:
            print(f"[FAILED] {e}")
            continue
    
    print("[ERROR] All download attempts failed!")
    print("\nManual download instructions:")
    print("1. Visit: https://github.com/opencv/opencv/blob/master/data/haarcascades/haarcascade_cars.xml")
    print("2. Click 'Raw' button")
    print("3. Save the file as 'haarcascade_cars.xml'")
    print(f"4. Place it in: {output_path.parent}")
    return False

if __name__ == "__main__":
    download_cascade()
