# HƯỚNG DẪN TÁI LẬP THỰC NGHIỆM

## 1. Môi trường thực nghiệm

Thông tin môi trường và phiên bản thư viện được ghi tại `environment.txt`.

Random seed: 42.

## 2. Dữ liệu

Dataset: Online Shoppers Purchasing Intention Dataset.

Sau khi loại bỏ 125 bản ghi trùng lặp, dữ liệu còn 12.205 phiên truy cập.

| Tập dữ liệu | Số mẫu | Không mua | Có mua |
|---|---:|---:|---:|
| Train | 8.543 | 7.207 | 1.336 |
| Validation | 1.831 | 1.545 | 286 |
| Test | 1.831 | 1.545 | 286 |

## 3. Quy trình thực nghiệm

- Tiền xử lý bằng Pipeline và ColumnTransformer.
- Stratified 5-Fold Cross Validation trên tập Train.
- Tối ưu siêu tham số bằng Average Precision (PR-AUC).
- Lựa chọn ngưỡng phân loại trên tập Validation.
- Đánh giá cuối cùng trên tập Test.
- Sử dụng Confusion Matrix, Feature Importance và SHAP để giải thích mô hình.
- Sử dụng Bootstrap để ước lượng khoảng tin cậy 95%.

## 4. Kết quả

Các bảng kết quả được lưu trong thư mục `results/`, gồm:

- `split_class_distribution.csv`
- `hyperparameter_tuning.csv`
- `validation_threshold_results.csv`
- `test_metrics.csv`
- `confusion_matrix_values.csv`
- `test_metrics_confidence_intervals.csv`

## 5. Nhật ký thực nghiệm

- `environment.txt`: thông tin môi trường.
- `run.log`: nhật ký và kết quả thực nghiệm.
