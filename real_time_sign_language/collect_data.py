
import os
import cv2
import mediapipe as mp
import pickle

# Setup MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

mp_drawing_styles = mp.solutions.drawing_styles

hands = mp_hands.Hands(static_image_mode=True, min_detection_confidence=0.3)

# Make paths absolute directly
script_dir = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(script_dir, 'data')

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

number_of_classes = 3
dataset_size = 100

# Labels to match main.py
labels_map = {0: 'Hello yash', 1: 'victory', 2: 'Yes'}

cap = cv2.VideoCapture(0)

print("Starting data collection...")
print(f"Collecting data for {number_of_classes} classes. {dataset_size} samples per class.")
print("Press 'Q' to start collecting for a class when prompted.")

for j in range(number_of_classes):
    label_name = labels_map.get(j, f"Class {j}")
    if not os.path.exists(os.path.join(DATA_DIR, str(j))):
        os.makedirs(os.path.join(DATA_DIR, str(j)))

    print(f'Collecting data for class {j} ({label_name})')

    done = False
    while True:
        ret, frame = cap.read()
        cv2.putText(frame, f'Ready? Press "Q" for {label_name} ! :)', (100, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2,
                    cv2.LINE_AA)
        cv2.imshow('frame', frame)
        if cv2.waitKey(25) == ord('q'):
            break

    counter = 0
    while counter < dataset_size:
        ret, frame = cap.read()
        cv2.imshow('frame', frame)
        
        # Display progress
        cv2.putText(frame, f'Collecting {label_name}: {counter}/{dataset_size}', (100, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 2, cv2.LINE_AA)
        cv2.imshow('frame', frame)
        
        cv2.waitKey(25)
        cv2.imwrite(os.path.join(DATA_DIR, str(j), '{}.jpg'.format(counter)), frame)

        counter += 1

cap.release()
cv2.destroyAllWindows()
