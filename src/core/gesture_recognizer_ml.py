import os
import numpy as np
import tensorflow as tf

class NeuralGestureRecognizer:
    def __init__(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(current_dir, '..', 'dataset', 'hand_gesture_cnn_mlp.tflite')
        
        self.interpreter = tf.lite.Interpreter(model_path=model_path)
        self.interpreter.allocate_tensors()
        
        self.input_details = self.interpreter.get_input_details()
        self.output_details = self.interpreter.get_output_details()
        
        self.labels = ['dislike', 'fist', 'like', 'one', 'peace', 'three']
        self.LANDMARK_COUNT = 21
        self.CONFIDENCE_THRESHOLD = 0.7

    def _pre_process_landmark(self, landmark_list):
        coords = np.array([lm[3:6] for lm in landmark_list], dtype=np.float32)

        base_x, base_y, base_z = coords[0]
        coords[:, 0] -= base_x
        coords[:, 1] -= base_y
        coords[:, 2] -= base_z

        max_value = np.max(np.abs(coords))
        if max_value > 0:
            coords = coords / max_value

        return np.expand_dims(coords, axis=0)

    def recognize(self, lmList):
        if len(lmList) != self.LANDMARK_COUNT:
            return "UNKNOWN"

        input_data = self._pre_process_landmark(lmList)
        self.interpreter.set_tensor(self.input_details[0]['index'], input_data)
        self.interpreter.invoke()
        
        predict_result = self.interpreter.get_tensor(self.output_details[0]['index'])[0]
        class_id = np.argmax(predict_result)
        score = predict_result[class_id]
        
        return self.labels[class_id] if score > self.CONFIDENCE_THRESHOLD else "UNKNOWN"
