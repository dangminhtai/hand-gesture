import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

import cv2
import numpy as np
import time
from core.hand_detector import HandDetector
from core.image_processor import ImageProcessor
from core.gesture_recognizer_ml import NeuralGestureRecognizer
from core.iot_controller import IoTController

CAMERA_INDEX = 0
FPS_SLEEP = 0.1
LANDMARK_COUNT = 21

COLOR_RED = (0, 0, 255)
COLOR_YELLOW = (0, 255, 255)
COLOR_GREEN = (0, 255, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_CYAN = (255, 255, 0)

def main():
    cap = cv2.VideoCapture(CAMERA_INDEX)
    
    if not cap.isOpened():
        print("Camera Error")
        return
    
    detector = HandDetector()
    processor = ImageProcessor()
    recognizer = NeuralGestureRecognizer()
    iot = IoTController()
    pTime = 0

    while True:
        success, img = cap.read()
        if not success:
            time.sleep(FPS_SLEEP)
            continue
            
        img = cv2.flip(img, 1)

        enhanced_img, skin_mask = processor.process_pipeline(img)
        mask_bgr = cv2.cvtColor(skin_mask, cv2.COLOR_GRAY2BGR)

        img_drawn = detector.find_hands(enhanced_img)
        lmList = detector.find_position(enhanced_img, draw=False)
        
        gesture_name = "UNKNOWN"
        action_text = ""
        if len(lmList) == LANDMARK_COUNT:
            gesture_name = recognizer.recognize(lmList)
            
            GESTURE_TO_ACTION = {
                "like": "Bat den",
                "dislike": "Tat den",
                "fist": "Tat quat",
                "one": "Quat so 1",
                "peace": "Quat so 2",
                "three": "Quat so 3"
            }
            action_text = GESTURE_TO_ACTION.get(gesture_name, "")
                
            cv2.putText(img_drawn, f'Gesture: {gesture_name}', (10, 100), 
                        cv2.FONT_HERSHEY_PLAIN, 2, COLOR_RED, 3)
            if action_text:
                cv2.putText(img_drawn, f'Action : {action_text}', (10, 140), 
                            cv2.FONT_HERSHEY_PLAIN, 2, COLOR_YELLOW, 3)
                iot.send_action(action_text)

        cTime = time.time()
        fps = 1 / (cTime - pTime) if pTime > 0 else 0
        pTime = cTime
        
        cv2.putText(img_drawn, f'FPS: {int(fps)}', (10, 50), cv2.FONT_HERSHEY_PLAIN, 2, COLOR_GREEN, 2)
        cv2.putText(img_drawn, iot.get_status_text(), (10, 180), cv2.FONT_HERSHEY_PLAIN, 2, COLOR_CYAN, 2)
        cv2.putText(mask_bgr, 'Binary Mask', (10, 50), cv2.FONT_HERSHEY_PLAIN, 2, COLOR_WHITE, 2)

        combined = np.hstack((img_drawn, mask_bgr))
        cv2.imshow("Hand Tracking & Image Processing", combined)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    iot.disconnect()
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
