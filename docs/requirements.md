# Requirements Document

## 1. Tổng quan dự án

Dự án xây dựng hệ thống nhận diện cử chỉ tay theo thời gian thực bằng webcam, xử lý ảnh bằng OpenCV, nhận diện bàn tay bằng MediaPipe, sau đó gửi lệnh điều khiển thiết bị IoT trong Cisco Packet Tracer.

Hệ thống hướng tới mô hình nhà thông minh, trong đó các cử chỉ tay được ánh xạ thành các hành động như bật/tắt đèn, bật/tắt quạt, hoặc điều khiển cửa.

## 2. Mục tiêu

* Nhận diện bàn tay realtime từ webcam.
* Trích xuất 21 landmarks của bàn tay bằng MediaPipe.
* Tiền xử lý ảnh để cải thiện chất lượng nhận diện.
* Xây dựng mô hình Machine Learning (CNN+MLP) để phân loại cử chỉ tay thay vì tính toán hình học thủ công.
* Gửi lệnh điều khiển sang thiết bị IoT trong mô phỏng Cisco Packet Tracer.
* Hiển thị giao diện demo có camera, skeleton tay, tên gesture, trạng thái thiết bị và FPS.
* Đánh giá hiệu năng hệ thống theo độ chính xác, độ trễ và khả năng hoạt động trong nhiều điều kiện ánh sáng.

## 3. Phạm vi hệ thống

### 3.1. In-scope

* Webcam capture bằng OpenCV.
* Nhận diện tay và vẽ skeleton.
* Xử lý ảnh: grayscale, Gaussian blur, threshold, morphology, giảm nhiễu, cải thiện ánh sáng.
* Nhận diện gesture thông qua mô hình Neural Network (TensorFlow Lite).
* Giao tiếp với mô phỏng IoT bằng Serial, MQTT hoặc HTTP.
* Điều khiển các thiết bị trong Packet Tracer.
* Giao diện hiển thị kết quả realtime.

### 3.2. Out-of-scope

* Huấn luyện mô hình deep learning phức tạp (như LSTM, Transformer) cho video/chuỗi khung hình. Mọi nhận diện đều xử lý trên frame tĩnh.
* Điều khiển thiết bị IoT vật lý ngoài môi trường mô phỏng.
* Nhận diện đa người dùng cùng lúc.
* Nhận diện gesture phức tạp ở mức ngôn ngữ ký hiệu đầy đủ.

## 4. Yêu cầu chức năng

### 4.1. Nhận diện bàn tay realtime

* Hệ thống phải đọc video từ webcam.
* Hệ thống phải phát hiện bàn tay trong khung hình.
* Hệ thống phải trích xuất đủ 21 landmarks của bàn tay khi nhận diện thành công.
* Hệ thống phải vẽ skeleton tay lên khung hình realtime.

### 4.2. Tiền xử lý ảnh

* Hệ thống phải hỗ trợ grayscale.
* Hệ thống phải hỗ trợ Gaussian blur để làm mượt ảnh.
* Hệ thống phải hỗ trợ threshold để tách vùng quan tâm.
* Hệ thống phải hỗ trợ morphology để giảm nhiễu.
* Hệ thống phải hỗ trợ cải thiện ánh sáng khi điều kiện môi trường kém.

### 4.3. Nhận diện gesture

* Hệ thống phải chuẩn hóa tọa độ của 21 landmarks.
* Hệ thống phải dùng mô hình mạng nơ-ron (CNN + MLP) để phân loại.
* Hệ thống phải ánh xạ gesture sang hành động điều khiển.

Ví dụ:

* 👍 → bật đèn
* ✊ → tắt đèn
* ✌️ → bật quạt

### 4.4. Giao tiếp IoT

* Hệ thống phải gửi lệnh từ Python sang thiết bị đích.
* Hệ thống phải hỗ trợ ít nhất một trong ba phương thức: Serial, MQTT, HTTP.
* Hệ thống phải phản hồi trạng thái lệnh đã gửi.
* Hệ thống phải nhận diện trạng thái thiết bị để hiển thị trên giao diện.

### 4.5. Mô phỏng nhà thông minh

* Hệ thống phải tích hợp với mô hình nhà thông minh trong Cisco Packet Tracer.
* Hệ thống phải điều khiển được ít nhất các thiết bị sau:

  * đèn
  * quạt
  * cửa
  * cảm biến

### 4.6. Giao diện demo

* Hệ thống phải hiển thị video từ camera.
* Hệ thống phải hiển thị skeleton tay.
* Hệ thống phải hiển thị gesture đang được nhận diện.
* Hệ thống phải hiển thị trạng thái thiết bị IoT.
* Hệ thống phải hiển thị FPS realtime.

### 4.7. Đánh giá hệ thống

* Hệ thống phải đo được độ chính xác nhận diện gesture.
* Hệ thống phải đo được FPS xử lý.
* Hệ thống phải đo được độ trễ điều khiển.
* Hệ thống phải đánh giá ảnh hưởng của ánh sáng và nền phức tạp.

## 5. Yêu cầu phi chức năng

* Hệ thống phải hoạt động realtime trên webcam phổ thông.
* Hệ thống phải dễ triển khai trên máy tính cá nhân.
* Hệ thống phải có cấu trúc code rõ ràng, dễ mở rộng.
* Hệ thống phải ưu tiên tính ổn định hơn độ phức tạp mô hình.
* Hệ thống phải có khả năng demo trực quan khi báo cáo và bảo vệ.

## 6. Công nghệ sử dụng

* Python
* OpenCV
* MediaPipe
* Cisco Packet Tracer
* Serial / MQTT / HTTP

## 7. Luồng xử lý tổng quát

```text
Camera
↓
OpenCV preprocessing
↓
MediaPipe detect hand
↓
Extract landmarks
↓
Gesture recognition
↓
Send IoT command
↓
Packet Tracer smart home device
```

## 8. Tiêu chí hoàn thành

* Webcam phát hiện tay realtime ổn định.
* Skeleton tay hiển thị đúng trên khung hình.
* Gesture cơ bản được nhận diện chính xác.
* Lệnh điều khiển được gửi thành công sang mô phỏng IoT.
* Giao diện demo hiển thị đầy đủ thông tin cần thiết.
* Có số liệu đánh giá hiệu năng và độ chính xác.

## 9. Rủi ro và hạn chế

* Ánh sáng yếu làm giảm độ chính xác.
* Nền phức tạp có thể gây nhiễu nhận diện.
* Che khuất bàn tay làm mất landmark.
* Độ trễ có thể tăng nếu xử lý ảnh quá nặng.
* Packet Tracer phụ thuộc vào cách cấu hình mô phỏng và kênh giao tiếp.

## 10. Hướng phát triển

* Bổ sung nhiều gesture hơn.
* Tối ưu tốc độ xử lý.
* Mở rộng sang nhiều thiết bị IoT hơn.
* Thêm chế độ điều khiển bằng nhiều tay.
* Thêm lưu log và thống kê lịch sử thao tác.
