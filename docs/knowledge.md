**Chương 2: Nâng cao chất lượng ảnh trong miền không gian (Spatial Domain)**
Trong miền không gian, các thao tác được thực hiện bằng cách thao tác trực tiếp lên các điểm ảnh (pixel). Các kỹ thuật chính bao gồm:
*   **Các phép toán không gian:** Bao gồm biến đổi cường độ đơn pixel (như tạo ảnh âm bản, kéo dãn độ tương phản), phép toán trên vùng lân cận, và biến đổi hình học (thu phóng, xoay, tịnh tiến).
*   **Bộ lọc làm mịn (Lowpass/Smoothing filters):** Bao gồm lọc trung bình (box filter), lọc trung vị và lọc Gaussian. Các bộ lọc này giúp giảm nhiễu và làm mờ ảnh. Tuy nhiên, do chúng làm mờ các sự chuyển đổi cường độ sắc nét nên thường gây ra tác dụng phụ là làm mờ biên cạnh (edges) của vật thể. Hàm lọc trung vị là một hàm phi tuyến tính.
*   **Bộ lọc làm sắc nét (Highpass filters):** Tiêu biểu là bộ lọc Sobel (tính toán gradient theo hướng x và y) được sử dụng để trích xuất các biên cạnh trong ảnh.

**Chương 3: Nâng cao chất lượng ảnh trong miền tần số (Frequency Domain)**
Phương pháp này sử dụng **biến đổi Fourier** để biểu diễn hình ảnh dưới dạng sự kết hợp tuyến tính của các tín hiệu hình sin với nhiều tần số khác nhau, qua đó chuyển ảnh từ miền không gian sang miền tần số.
*   **Nguyên lý lọc:** Tích chập của hai hàm trong miền không gian tương đương với phép nhân của chúng trong miền tần số. Quá trình lọc bao gồm việc nhân biến đổi Fourier của ảnh với một hàm bộ lọc, sau đó dùng biến đổi Fourier nghịch đảo để đưa ảnh về lại miền không gian.
*   **Lọc thông thấp (Lowpass):** Loại bỏ các thành phần tần số cao để làm mịn ảnh, bao gồm các bộ lọc Ideal, Butterworth và Gaussian.
*   **Lọc thông cao (Highpass):** Loại bỏ các thành phần tần số thấp để làm sắc nét ảnh, bao gồm các bộ lọc Ideal, Butterworth, Gaussian và Laplacian.

**Chương 4: Xử lý ảnh hình thái học (Morphological Image Processing)**
Dựa trên lý thuyết tập hợp, hình thái học toán học là công cụ mạnh mẽ để trích xuất các thành phần ảnh, phục vụ cho việc biểu diễn và mô tả hình dạng vùng.
*   **Phép co (Erosion) và Phép giãn (Dilation):** Phép co giúp thu nhỏ vật thể và loại bỏ các chi tiết thừa nhỏ nhặt. Ngược lại là phép giãn.
*   **Phép mở (Opening):** Thực hiện phép co sau đó là phép giãn, giúp làm mịn đường viền và loại bỏ các phần nhô ra.
*   **Phép đóng (Closing):** Thực hiện phép giãn sau đó là phép co, giúp làm mịn các đường viền, hợp nhất các vết đứt gãy hẹp, lấp đầy các lỗ nhỏ và khe hở.
*   **Ứng dụng và thuật toán cơ bản:** Rút trích biên (được tính bằng cách lấy ảnh gốc trừ đi ảnh sau khi thực hiện phép co), tô đầy vùng, trích xuất thành phần liên thông, trích xuất xương (skeletons), phép biến đổi Hit-or-Miss dùng để dò tìm các hình dáng cụ thể.

**Chương 5: Phân vùng ảnh (Segmentation)**
Phân vùng ảnh là quá trình chia một bức ảnh thành các vùng liên thông dựa trên tính tương đồng bên trong mỗi vùng (cường độ, màu sắc, kết cấu) và sự khác biệt giữa các vùng lân cận (như các biên cạnh).
*   **Dựa trên sự không liên tục:** Dùng các mặt nạ để quét qua ảnh nhằm phát hiện điểm, đường thẳng và biên cạnh. Ví dụ, biến đổi Hough được dùng để tìm các đường thẳng.
*   **Phân ngưỡng (Thresholding):** Sử dụng các hàm mật độ xác suất để phân ngưỡng toàn cục hoặc thích ứng, nhằm giảm thiểu tối đa xác suất phân loại sai giữa điểm ảnh nền và vật thể.
*   **Phân vùng theo miền (Region-Based):** Bao gồm phương pháp phát triển vùng (Region growing) và phân tách vùng (Region splitting - thường sử dụng cấu trúc cây tứ phân Quadtree để quyết định cách chia vùng).
*   **Morphological Watersheds (Đường phân thủy):** Xem hình ảnh như một không gian 3D (tọa độ không gian và mức xám) để tìm ra các đường phân thủy phân chia các lưu vực ảnh.
*   Ngoài ra còn có phân vùng dựa trên chuyển động bằng cách sử dụng ảnh chiều sâu (từ Kinect) hoặc trừ nền video.

**Chương 6: Rút trích đặc trưng (Feature Extraction)**
Sau khi phân vùng, các tập hợp pixel cần được chuyển đổi sang dạng phù hợp để xử lý tiếp bằng cách phát hiện các đặc trưng và mô tả chúng bằng các thuộc tính định lượng.
*   **Trích xuất hình dạng bằng Moments:** Sử dụng moment bậc 0 (diện tích), bậc 1 (trọng tâm) và bậc 2.
*   **Giảm chiều dữ liệu:** Các kỹ thuật như PCA (Phân tích thành phần chính) và LDA được dùng để tìm ra một tập hợp các đặc trưng mới giúp cải thiện độ chính xác phân loại trong khi giảm kích thước dữ liệu.
*   **Đặc trưng Haar-like:** Dựa trên sự chênh lệch cường độ giữa các vùng chữ nhật liền kề, được tính toán rất nhanh nhờ cấu trúc Summed Area Table (SAT). Rất hiệu quả trong dò tìm khuôn mặt.
*   **LBPH (Local Binary Pattern):** Dùng để mô tả hành vi không gian của giá trị cường độ trong vùng lân cận, phổ biến trong phân tích kết cấu và nhận dạng khuôn mặt.
*   **HOG (Histogram of Oriented Gradient):** Trích xuất đặc trưng bằng cách tính toán gradient tại mỗi pixel và gộp thành biểu đồ định hướng trên từng khối.
*   **SIFT và SURF:** Cung cấp các đặc trưng (keypoints) bất biến với sự thay đổi kích thước và phép quay. SURF sử dụng các bộ lọc phản hồi Haar wavelet nên có tốc độ nhanh và hiệu quả đối sánh tốt hơn.

**Chương 7: Nhận dạng mẫu (Pattern Recognition)**
Nhận dạng mẫu là quá trình phân loại và gán các mẫu (pattern) vào các lớp tương ứng. Các mẫu thường được sắp xếp dưới dạng Vector, Chuỗi (String) hoặc Cây (Tree).
*   **Mạng Nơ-ron (Neural Network):** Hệ thống bao gồm các đơn vị kết nối với nhau thông qua trọng số. Mạng sử dụng các hàm kích hoạt, luật truyền bớt và luật học. Việc học bao gồm học tham số (cập nhật trọng số kết nối) và học cấu trúc (thay đổi cấu trúc mạng).
*   **Tập dữ liệu huấn luyện:** Để mạng nơ-ron hoạt động tốt và tránh tình trạng "học vẹt" (overfitting), tập huấn luyện cần phải đại diện cho quần thể chung, chứa các thành viên của từng lớp và phải bao gồm một phạm vi rộng các biến thể hoặc hiệu ứng nhiễu.