# HƯỚNG DẪN TÁI LẬP THỰC NGHIỆM

## 1. Môi trường thực nghiệm

Thực nghiệm được triển khai bằng Python và các thư viện học máy, xử lý dữ liệu và giải thích mô hình.

Thông tin chi tiết về môi trường và phiên bản thư viện được ghi trong file `environment.txt`.

- Random seed chính: `42`.
- Các thư viện chính: `pandas`, `numpy`, `scikit-learn`, `joblib`, `shap`, `matplotlib`, `seaborn`.
- Mô hình được xây dựng bằng `Pipeline` và `ColumnTransformer` nhằm đảm bảo quy trình tiền xử lý và huấn luyện nhất quán.

## 2. Dữ liệu thực nghiệm

**Tên bộ dữ liệu:** Online Shoppers Purchasing Intention Dataset.

Dữ liệu ban đầu gồm 12.330 bản ghi. Sau khi kiểm tra và loại bỏ 125 bản ghi trùng lặp, bộ dữ liệu còn lại **12.205 phiên truy cập**.

Dữ liệu được chia thành ba tập Train, Validation và Test theo phương pháp phân tầng (Stratified Split), nhằm duy trì tỷ lệ giữa hai lớp mục tiêu.

| Tập dữ liệu | Số mẫu | Không mua | Có mua |
|---|---:|---:|---:|
| Train | 8.543 | 7.207 | 1.336 |
| Validation | 1.831 | 1.545 | 286 |
| Test | 1.831 | 1.545 | 286 |
| **Tổng** | **12.205** | **10.297** | **1.908** |

Trong đó:
- Lớp 0: Phiên truy cập không phát sinh mua hàng.
- Lớp 1: Phiên truy cập có phát sinh mua hàng.

## 3. Quy trình thực nghiệm

Quy trình thực nghiệm được thực hiện theo các bước sau:

1. **Tiền xử lý dữ liệu:** Kiểm tra dữ liệu, xử lý bản ghi trùng lặp và xây dựng Pipeline kết hợp ColumnTransformer để thực hiện các bước biến đổi đặc trưng.
2. **Chia tập dữ liệu:** Chia dữ liệu thành Train, Validation và Test bằng phương pháp Stratified Split.
3. **Huấn luyện mô hình:** Xây dựng và huấn luyện ba mô hình Logistic Regression, Decision Tree và Random Forest.
4. **Đánh giá và tối ưu siêu tham số:** Sử dụng Stratified 5-Fold Cross Validation trên tập Train; Average Precision (PR-AUC) được sử dụng làm tiêu chí tối ưu siêu tham số.
5. **Lựa chọn ngưỡng phân loại:** Sử dụng tập Validation để lựa chọn ngưỡng quyết định phù hợp cho từng mô hình.
6. **Đánh giá mô hình:** Đánh giá hiệu quả cuối cùng trên tập Test thông qua Accuracy, Precision, Recall, F1-score, ROC-AUC và PR-AUC.
7. **Phân tích kết quả:** Sử dụng Confusion Matrix để phân tích dự đoán đúng và sai; đồng thời đánh giá Feature Importance và SHAP để giải thích mức độ ảnh hưởng của các đặc trưng đến dự đoán.
8. **Đánh giá độ tin cậy:** Sử dụng Bootstrap để ước lượng khoảng tin cậy 95% cho các chỉ số đánh giá.

## 4. Kết quả thực nghiệm

Các bảng số liệu và kết quả đánh giá được lưu trong thư mục `results/` của dự án, bao gồm:

| Tệp kết quả | Nội dung |
|---|---|
| `split_class_distribution.csv` | Phân bố lớp mục tiêu trong các tập Train, Validation và Test |
| `hyperparameter_tuning.csv` | Kết quả tối ưu siêu tham số |
| `validation_threshold_results.csv` | Kết quả đánh giá và lựa chọn ngưỡng trên Validation |
| `test_metrics.csv` | Các chỉ số đánh giá cuối cùng trên Test |
| `confusion_matrix_values.csv` | Giá trị Confusion Matrix của các mô hình |
| `test_metrics_confidence_intervals.csv` | Khoảng tin cậy 95% của các chỉ số đánh giá |

Ngoài ra, các biểu đồ, kết quả giải thích SHAP và những phân tích bổ sung được lưu trong các thư mục con tương ứng của `results/`.

## 5. Nhật ký và khả năng tái lập

Các tệp phục vụ kiểm tra môi trường và theo dõi quá trình thực nghiệm bao gồm:

- `environment.txt`: Ghi nhận phiên bản Python và các thư viện được sử dụng.
- `run.log`: Lưu nhật ký và kết quả của quá trình thực nghiệm.
- `run_multi_seed.log`: Nhật ký thực nghiệm với nhiều giá trị random seed.
- `README_reproduction.md`: Tài liệu hướng dẫn tái lập thực nghiệm.

Để tái lập kết quả, cần sử dụng đúng phiên bản thư viện được ghi trong `environment.txt`, giữ nguyên cấu hình tiền xử lý, cách chia dữ liệu và các tham số thực nghiệm tương ứng.

**Lưu ý:** Kết quả tái lập có thể có sai khác nhỏ tùy thuộc vào môi trường thực thi và phiên bản thư viện.
