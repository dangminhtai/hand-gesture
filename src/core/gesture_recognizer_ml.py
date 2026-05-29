import os
import numpy as np
import tensorflow as tf

class NeuralGestureRecognizer:
    def __init__(self):
        # Đường dẫn tới mô hình TFLite (được train và lưu ở thư mục dataset)
        current_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(current_dir, '..', 'dataset', 'hand_gesture_cnn_mlp.tflite')
        
        # Khởi tạo TFLite Interpreter
        self.interpreter = tf.lite.Interpreter(model_path=model_path)
        self.interpreter.allocate_tensors()
        
        self.input_details = self.interpreter.get_input_details()
        self.output_details = self.interpreter.get_output_details()
        
        # Nhãn được tự động sắp xếp theo Alphabet bằng LabelEncoder trong file train
        self.labels = ['dislike', 'fist', 'like', 'one', 'peace', 'three']

    def _pre_process_landmark(self, landmark_list):
        """
        Tiền xử lý dữ liệu đầu vào cho CNN (chuẩn hóa tọa độ x, y, z thành shape 1x21x3)
        """
        # Lấy raw x, y, z từ index 3, 4, 5 (đã được sửa lại trong hand_detector)
        coords = np.array([lm[3:6] for lm in landmark_list], dtype=np.float32)

        # Chuyển tọa độ về tương đối so với gốc cổ tay (index 0)
        base_x, base_y, base_z = coords[0]
        coords[:, 0] -= base_x
        coords[:, 1] -= base_y
        coords[:, 2] -= base_z

        # Chuẩn hóa (chia cho giá trị tuyệt đối lớn nhất để scale về [-1, 1])
        max_value = np.max(np.abs(coords))
        if max_value > 0:
            coords = coords / max_value

        # Mở rộng shape thành (1, 21, 3) để khớp input_shape của CNN
        return np.expand_dims(coords, axis=0)

    def recognize(self, lmList):
        """
        Dự đoán cử chỉ với mô hình TFLite
        """
        if len(lmList) != 21:
            return "UNKNOWN"

        # Tiền xử lý
        input_data = self._pre_process_landmark(lmList)
        
        # Đẩy dữ liệu vào Tensor đầu vào
        self.interpreter.set_tensor(self.input_details[0]['index'], input_data)
        
        # Chạy dự đoán
        self.interpreter.invoke()
        
        # Lấy kết quả từ Tensor đầu ra
        predict_result = self.interpreter.get_tensor(self.output_details[0]['index'])[0]
        
        class_id = np.argmax(predict_result)
        score = predict_result[class_id]
        
        # Ngưỡng tin cậy (chỉ nhận diện nếu tự tin > 70%)
        if score > 0.7:
            return self.labels[class_id]
        else:
            return "UNKNOWN"
