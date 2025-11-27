import cv2
import numpy as np
import sys
import time

def nothing(x):
    pass

def create_sample_image():
    # Create a colorful sample image
    img = np.zeros((400, 600, 3), dtype=np.uint8)
    # Red rectangle
    cv2.rectangle(img, (50, 50), (200, 350), (0, 0, 255), -1)
    # Green circle
    cv2.circle(img, (300, 200), 100, (0, 255, 0), -1)
    # Blue triangle
    pts = np.array([[400, 350], [500, 50], [550, 350]], np.int32)
    cv2.fillPoly(img, [pts], (255, 0, 0))
    return img

def main():
    print("Starting Color Filters...")
    print("Controls:")
    print("  Trackbars: Adjust R, G, B channels")
    print("  'r': Reset filters")
    print("  's': Save image")
    print("  'q': Quit")

    # Load image
    img = None
    if len(sys.argv) > 1:
        filepath = sys.argv[1]
        img = cv2.imread(filepath)
        if img is None:
            print(f"Error: Could not read file {filepath}")
            print("Using sample image instead.")
    
    if img is None:
        img = create_sample_image()
        print("Loaded sample image.")

    # Resize if too big
    if img.shape[0] > 800 or img.shape[1] > 1200:
        scale = min(800/img.shape[0], 1200/img.shape[1])
        new_w = int(img.shape[1] * scale)
        new_h = int(img.shape[0] * scale)
        img = cv2.resize(img, (new_w, new_h))

    window_name = 'Color Filters'
    cv2.namedWindow(window_name)

    # Trackbars for R, G, B
    # Default to 100 (which we will treat as 100% or 1.0 multiplier)
    # Range 0 to 200 (0.0 to 2.0)
    cv2.createTrackbar('Red', window_name, 100, 200, nothing)
    cv2.createTrackbar('Green', window_name, 100, 200, nothing)
    cv2.createTrackbar('Blue', window_name, 100, 200, nothing)

    while True:
        # Get trackbar positions
        r_scale = cv2.getTrackbarPos('Red', window_name) / 100.0
        g_scale = cv2.getTrackbarPos('Green', window_name) / 100.0
        b_scale = cv2.getTrackbarPos('Blue', window_name) / 100.0

        # Apply filters
        # Split channels
        b, g, r = cv2.split(img)

        # Multiply channels by scale
        # Use clip to ensure we don't wrap around uint8
        b_filtered = np.clip(b * b_scale, 0, 255).astype(np.uint8)
        g_filtered = np.clip(g * g_scale, 0, 255).astype(np.uint8)
        r_filtered = np.clip(r * r_scale, 0, 255).astype(np.uint8)

        # Merge back
        filtered_img = cv2.merge([b_filtered, g_filtered, r_filtered])

        cv2.imshow(window_name, filtered_img)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            break
        elif key == ord('s'):
            timestamp = int(time.time())
            filename = f"filtered_{timestamp}.jpg"
            cv2.imwrite(filename, filtered_img)
            print(f"Saved {filename}")
        elif key == ord('r'):
            cv2.setTrackbarPos('Red', window_name, 100)
            cv2.setTrackbarPos('Green', window_name, 100)
            cv2.setTrackbarPos('Blue', window_name, 100)
            print("Reset filters")

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
