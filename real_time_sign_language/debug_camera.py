
import cv2

print("Attempting to open camera...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open video device 0.")
    print("Trying device 1...")
    cap = cv2.VideoCapture(1)
    if not cap.isOpened():
        print("Error: Could not open video device 1 either.")
    else:
        print("Success: Opened video device 1.")
        cap.release()
else:
    print("Success: Opened video device 0.")
    ret, frame = cap.read()
    if not ret:
        print("Error: Camera opened but failed to read frame.")
    else:
        print(f"Success: Read frame of shape {frame.shape}")
    cap.release()
