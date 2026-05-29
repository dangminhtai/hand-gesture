import cv2
import numpy as np

class ImageProcessor:
    def __init__(self):
        # Thiết lập bộ lọc CLAHE để cải thiện contrast
        self.clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        
        # Ngưỡng màu da trong không gian HSV
        # Ngưỡng dưới: Hue [0, 20], Sat [40, 255], Val [80, 255]
        # (Đây là khoảng hẹp thường dùng để tách màu da cơ bản)
        self.lower_skin = np.array([0, 40, 80], dtype=np.uint8)
        self.upper_skin = np.array([20, 255, 255], dtype=np.uint8)

    def enhance_low_light(self, img):
        """
        Cải thiện chất lượng ảnh khi ánh sáng yếu dùng CLAHE trên không gian LAB.
        """
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l_channel, a, b = cv2.split(lab)
        
        # Cân bằng histogram tự thích ứng cho kênh sáng L
        l_channel = self.clahe.apply(l_channel)
        
        lab = cv2.merge((l_channel, a, b))
        enhanced_img = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        return enhanced_img

    def create_skin_mask(self, img):
        """
        Tạo binary mask cho vùng da tay.
        Bao gồm: Gaussian Blur, HSV Thresholding, và Morphology.
        """
        # Bước 1: Áp dụng Gaussian blur để giảm nhiễu trước
        blurred = cv2.GaussianBlur(img, (5, 5), 0)
        
        # Bước 2: Chuyển đổi sang HSV và tách ngưỡng
        hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, self.lower_skin, self.upper_skin)
        
        # Bước 3: Dùng Morphology để giảm nhiễu (Mở) và lấp đầy (Đóng)
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        
        # Khử các điểm nhiễu liti trên nền (Erosion -> Dilation)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
        
        # Lấp đầy các lỗ hổng bên trong vùng da (Dilation -> Erosion)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
        
        return mask

    def process_pipeline(self, img):
        """
        Kết hợp các bước xử lý ảnh để trả về ảnh gốc đã cải thiện sáng (nếu cần) và mask.
        """
        # Áp dụng nâng sáng nếu ảnh tối
        # Ở đây áp dụng luôn để so sánh
        enhanced = self.enhance_low_light(img)
        
        # Tạo mask màu da từ ảnh đã nâng sáng
        mask = self.create_skin_mask(enhanced)
        
        return enhanced, mask
