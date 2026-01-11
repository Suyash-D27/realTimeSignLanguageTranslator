
import cv2
import mediapipe as mp
import numpy as np

print("Testing MediaPipe...")

try:
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(static_image_mode=True, min_detection_confidence=0.3)
    
    # Create a dummy black image
    img = np.zeros((480, 640, 3), dtype=np.uint8)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    print("Processing image with MediaPipe Hands...")
    results = hands.process(img_rgb)
    
    print("MediaPipe processing successful (no results expected on blank image).")
    
except Exception as e:
    print(f"MediaPipe Error: {e}")
    import traceback
    traceback.print_exc()
