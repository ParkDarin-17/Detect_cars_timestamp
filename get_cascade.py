"""
Download haarcascade_cars.xml from multiple sources
"""
import urllib.request
import os
import sys

def download_cascade_file():
    output_file = r"c:\Detect_car_timestamp\haarcascade_cars.xml"
    
    # Try multiple mirror sources
    sources = [
        # Gitea mirrors
        "https://gitea.com/OpenCSV/opencv/raw/branch/4.x/data/haarcascades/haarcascade_cars.xml",
        # GitLab mirrors
        "https://gitlab.com/opencv/opencv/-/raw/4.x/data/haarcascades/haarcascade_cars.xml",
        # Direct GitHub API
        "https://api.github.com/repos/opencv/opencv/contents/data/haarcascades/haarcascade_cars.xml?ref=4.x",
        # Fallback URLs
        "https://github.com/opencv/opencv_contrib/raw/master/modules/face/data/cascades/haarcascade_cars.xml",
    ]
    
    for url in sources:
        try:
            print(f"[ATTEMPTING] {url}")
            urllib.request.urlretrieve(url, output_file)
            print(f"\n[SUCCESS] Downloaded cascade file to: {output_file}")
            
            # Verify file
            if os.path.getsize(output_file) > 1000:
                print("[OK] File size is valid")
                return True
            else:
                print("[WARN] File seems too small, trying next source...")
                os.remove(output_file)
        except Exception as e:
            print(f"[FAILED] {type(e).__name__}: {str(e)[:60]}")
            continue
    
    print("\n[ERROR] All download attempts failed!")
    return False

if __name__ == "__main__":
    if download_cascade_file():
        sys.exit(0)
    else:
        sys.exit(1)
