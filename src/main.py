import cv2
import numpy as np
import time
from core.hand_detector import HandDetector
from core.image_processor import ImageProcessor
from core.gesture_recognizer_ml import NeuralGestureRecognizer

def main():
    # Mở webcam
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Không thể mở webcam!")
        return

    print("Nhấn 'q' để thoát.")
    
    detector = HandDetector()
    processor = ImageProcessor()
    recognizer = NeuralGestureRecognizer()
    pTime = 0

    while True:
        success, img = cap.read()
        if not success:
            print("Không thể đọc từ webcam. Bỏ qua frame.")
            time.sleep(0.1)
            continue
            
        # Lật ảnh theo chiều ngang (hiệu ứng gương)
        img = cv2.flip(img, 1)

        # Xử lý ảnh số (Phase 3)
        enhanced_img, skin_mask = processor.process_pipeline(img)

        # Chuyển mask (1 kênh) sang BGR (3 kênh) để có thể ghép cạnh ảnh gốc
        mask_bgr = cv2.cvtColor(skin_mask, cv2.COLOR_GRAY2BGR)

        # Phát hiện và vẽ bàn tay trên ảnh đã cải thiện
        img_drawn = detector.find_hands(enhanced_img)
        
        # Có thể lấy danh sách tọa độ landmark nếu cần
        lmList = detector.find_position(enhanced_img, draw=False)
        
        # Phase 4: Nhận diện cử chỉ & Lệnh IoT
        gesture_name = "UNKNOWN"
        action_text = ""
        if len(lmList) == 21:
            gesture_name = recognizer.recognize(lmList)
            
            # Map gesture sang action
            GESTURE_TO_ACTION = {
                "like": "Bat den",
                "dislike": "Tat den",
                "fist": "Tat quat",
                "one": "Quat so 1",
                "peace": "Quat so 2",
                "three": "Quat so 3"
            }
            action_text = GESTURE_TO_ACTION.get(gesture_name, "")
                
            # Hiển thị Tên Gesture lên ảnh gốc
            cv2.putText(img_drawn, f'Gesture: {gesture_name}', (10, 100), 
                        cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 255), 3)
            if action_text:
                cv2.putText(img_drawn, f'Action : {action_text}', (10, 140), 
                            cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 255), 3)

        # Tính toán và hiển thị FPS
        cTime = time.time()
        fps = 1 / (cTime - pTime) if pTime > 0 else 0
        pTime = cTime
        cv2.putText(img_drawn, f'FPS: {int(fps)}', (10, 50), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
        cv2.putText(mask_bgr, 'Binary Mask', (10, 50), cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255), 2)

        # Ghép 2 ảnh theo chiều ngang
        combined = np.hstack((img_drawn, mask_bgr))

        # Hiển thị kết quả
        cv2.imshow("Hand Tracking & Image Processing", combined)

        # Nhấn 'q' để thoát
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Dọn dẹp tài nguyên
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
