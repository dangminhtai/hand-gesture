# Check Lists

## Phase 1 — Chuẩn bị môi trường

* [x] Cài Python.
* [x] Cài OpenCV.
* [x] Cài MediaPipe.
* [x] Cài Cisco Packet Tracer.
* [x] Kiểm tra `pip` hoạt động bình thường.
* [x] Chạy thử lệnh:

  ```bash
  pip install opencv-python mediapipe
  ```
* [x] Xác nhận webcam có thể truy cập từ máy.

## Phase 2 — Nhận diện bàn tay realtime

* [x] Tạo chương trình đọc webcam bằng OpenCV.
* [x] Hiển thị khung hình realtime từ camera.
* [x] Tích hợp MediaPipe Hands.
* [x] Detect được bàn tay trong khung hình.
* [x] Trích xuất đủ 21 landmarks.
* [x] Vẽ skeleton bàn tay lên video.
* [x] Kiểm tra hoạt động ổn định trong thời gian dài.

## Phase 3 — Xử lý ảnh số

* [x] Chuyển ảnh sang grayscale.
* [x] Áp dụng Gaussian blur.
* [x] Dùng threshold để tách vùng quan tâm.
* [x] Dùng morphology để giảm nhiễu.
* [x] Tối ưu giảm nhiễu từ nền phức tạp.
* [x] Cải thiện chất lượng ảnh khi ánh sáng yếu.
* [x] So sánh kết quả trước và sau tiền xử lý.

## Phase 4 — Nhận diện cử chỉ

* [x] Xác định ngón tay đang mở hoặc đóng.
* [x] Tính góc giữa các khớp ngón tay.
* [x] Tính vector hướng của từng ngón tay.
* [x] Viết logic nhận diện gesture bằng tay, không dùng classifier sẵn.
* [x] Ánh xạ gesture sang hành động.
* [x] Test các gesture cơ bản:

  * [x] 👍 bật đèn
  * [x] ✊ tắt đèn
  * [x] ✌️ bật quạt
* [x] Xử lý trường hợp nhận diện sai hoặc không đủ landmarks.

## Phase 4.5 — Trình diễn Huấn luyện Mạng Nơ-ron (Jupyter Notebook)
* [ ] **Bước 1**: Đọc dữ liệu (Data Representation - Vectors). Phân chia tập Train/Test (Tránh Over-fitting).
* [ ] **Bước 2**: Khởi tạo Mạng Nơ-ron (Feed-forward, Input/Hidden/Output layers).
* [ ] **Bước 3**: Cấu hình hàm Kích hoạt (Transfer Functions: ReLU, Softmax).
* [ ] **Bước 4**: Cấu hình luật học & Hàm mất mát (Learning Rule & Error Estimation: Back-propagation, Cross-Entropy).
* [ ] **Bước 5**: Huấn luyện (Training) và vẽ biểu đồ đánh giá (Evaluation).
* [ ] **Bước 6**: Xuất mô hình (Export Model).

## Phase 5 — Giao tiếp IoT

* [ ] Chọn phương thức giao tiếp: Serial, MQTT hoặc HTTP.
* [ ] Thiết kế format dữ liệu gửi lệnh.
* [ ] Viết hàm gửi lệnh từ Python.
* [ ] Kiểm tra nhận lệnh thành công ở phía thiết bị.
* [ ] Xử lý phản hồi trạng thái thiết bị.
* [ ] Đồng bộ trạng thái giữa Python và thiết bị mô phỏng.

## Phase 6 — Smart Home trên Cisco Packet Tracer

* [ ] Tạo hoặc import mô hình nhà thông minh `.pkt`.
* [ ] Thêm thiết bị đèn.
* [ ] Thêm thiết bị quạt.
* [ ] Thêm thiết bị cửa.
* [ ] Thêm cảm biến cần thiết.
* [ ] Kết nối mô hình với kênh điều khiển đã chọn.
* [ ] Kiểm tra bật/tắt thiết bị từ lệnh Python.
* [ ] Đảm bảo mô hình hoạt động đúng trong Packet Tracer.

## Phase 7 — Giao diện demo

* [ ] Hiển thị camera realtime.
* [ ] Hiển thị skeleton tay.
* [ ] Hiển thị tên gesture hiện tại.
* [ ] Hiển thị trạng thái thiết bị IoT.
* [ ] Hiển thị FPS realtime.
* [ ] Bố cục giao diện dễ nhìn, dễ demo.
* [ ] Kiểm tra giao diện không bị lag mạnh.

## Phase 8 — Đánh giá hệ thống

* [ ] Đo độ chính xác nhận diện gesture.
* [ ] Đo FPS trung bình.
* [ ] Đo độ trễ từ gesture đến hành động thiết bị.
* [ ] Test trong điều kiện ánh sáng tốt.
* [ ] Test trong điều kiện ánh sáng yếu.
* [ ] Test với nền đơn giản và nền phức tạp.
* [ ] Ghi lại các trường hợp lỗi hoặc nhận diện sai.
* [ ] Tổng hợp kết quả đánh giá.

## Phase 9 — Báo cáo & bảo vệ

* [ ] Mô tả bài toán và mục tiêu.
* [ ] Trình bày kiến thức xử lý ảnh số đã dùng.
* [ ] Giải thích thuật toán nhận diện gesture.
* [ ] Vẽ sơ đồ pipeline hệ thống.
* [ ] Mô tả cơ chế giao tiếp IoT.
* [ ] Nêu ưu điểm của hệ thống.
* [ ] Nêu nhược điểm và hạn chế.
* [ ] Đề xuất hướng phát triển.
* [ ] Chuẩn bị slide demo.
* [ ] Chuẩn bị kịch bản thuyết trình.

## Checklist tổng

* [ ] Hệ thống chạy realtime.
* [ ] Tay được nhận diện đúng.
* [ ] Gesture được phân loại đúng.
* [ ] Lệnh IoT được gửi thành công.
* [ ] Thiết bị mô phỏng phản hồi đúng.
* [ ] Giao diện demo hoạt động đầy đủ.
* [ ] Có số liệu đánh giá rõ ràng.
* [ ] Có tài liệu báo cáo hoàn chỉnh.
