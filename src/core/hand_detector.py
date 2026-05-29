import os
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

class HandDetector:
    def __init__(self, max_num_hands=2, min_detection_confidence=0.5, min_tracking_confidence=0.5):
        # Thiết lập base options với model_asset_path trỏ tới file model đã tải
        current_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(current_dir, 'hand_landmarker.task')
        base_options = python.BaseOptions(model_asset_path=model_path)
        
        # Thiết lập các options cho HandLandmarker
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=max_num_hands,
            min_hand_detection_confidence=min_detection_confidence,
            min_hand_presence_confidence=min_tracking_confidence,
            min_tracking_confidence=min_tracking_confidence,
            running_mode=vision.RunningMode.IMAGE
        )
        self.detector = vision.HandLandmarker.create_from_options(options)
        self.results = None
        
        # Danh sách các đường nối khớp ngón tay
        self.HAND_CONNECTIONS = [
            (0, 1), (1, 2), (2, 3), (3, 4),        # Ngón cái
            (0, 5), (5, 6), (6, 7), (7, 8),        # Ngón trỏ
            (5, 9), (9, 10), (10, 11), (11, 12),   # Ngón giữa
            (9, 13), (13, 14), (14, 15), (15, 16), # Ngón áp út
            (13, 17), (0, 17), (17, 18), (18, 19), (19, 20) # Ngón út
        ]

    def find_hands(self, img, draw=True):
        """
        Phát hiện bàn tay trong ảnh và vẽ skeleton nếu draw=True
        Trả về ảnh đã được vẽ (nếu có)
        """
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        # Tạo đối tượng mp.Image từ mảng numpy
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=imgRGB)
        
        # Detect bàn tay
        self.results = self.detector.detect(mp_image)

        if self.results and self.results.hand_landmarks:
            for hand_landmarks in self.results.hand_landmarks:
                if draw:
                    self.draw_landmarks(img, hand_landmarks)
        return img

    def draw_landmarks(self, img, hand_landmarks):
        """
        Hàm tự vẽ landmarks và connections lên ảnh do solutions API không có sẵn
        trên một số phiên bản Python 3.12
        """
        h, w, c = img.shape
        # Chuyển đổi landmark sang pixel coordinates
        pixels = [(int(lm.x * w), int(lm.y * h)) for lm in hand_landmarks]
        
        # Vẽ các kết nối
        for connection in self.HAND_CONNECTIONS:
            p1 = pixels[connection[0]]
            p2 = pixels[connection[1]]
            cv2.line(img, p1, p2, (0, 255, 0), 2)
            
        # Vẽ các điểm landmark
        for p in pixels:
            cv2.circle(img, p, 5, (255, 0, 255), cv2.FILLED)

    def find_position(self, img, hand_no=0, draw=True):
        """
        Trả về danh sách vị trí [id, cx, cy] của các landmark
        """
        lmList = []
        if self.results and self.results.hand_landmarks:
            if hand_no < len(self.results.hand_landmarks):
                myHand = self.results.hand_landmarks[hand_no]
                for id, lm in enumerate(myHand):
                    h, w, c = img.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lmList.append([id, cx, cy, lm.x, lm.y, lm.z])
                    if draw:
                        cv2.circle(img, (cx, cy), 5, (255, 0, 255), cv2.FILLED)
        return lmList
