import cv2
import numpy as np

class ImageProcessor:
    def __init__(self):
        self.clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        self.lower_skin = np.array([0, 40, 80], dtype=np.uint8)
        self.upper_skin = np.array([20, 255, 255], dtype=np.uint8)
        
        self.BLUR_KERNEL = (5, 5)
        self.MORPH_KERNEL = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        self.MORPH_ITERATIONS = 2

    def enhance_low_light(self, img):
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l_channel, a, b = cv2.split(lab)
        l_channel = self.clahe.apply(l_channel)
        lab = cv2.merge((l_channel, a, b))
        return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)

    def create_skin_mask(self, img):
        blurred = cv2.GaussianBlur(img, self.BLUR_KERNEL, 0)
        hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, self.lower_skin, self.upper_skin)
        
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, self.MORPH_KERNEL, iterations=self.MORPH_ITERATIONS)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, self.MORPH_KERNEL, iterations=self.MORPH_ITERATIONS)
        
        return mask

    def process_pipeline(self, img):
        enhanced = self.enhance_low_light(img)
        mask = self.create_skin_mask(enhanced)
        return enhanced, mask
