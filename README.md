# Online Shoppers Purchase Prediction

## 1. Giới thiệu đề tài

Đề tài xây dựng hệ thống dự đoán khả năng mua hàng của một phiên truy cập trong môi trường thương mại điện tử dựa trên dữ liệu hành vi của các phiên truy cập website.

Mỗi bản ghi trong bộ dữ liệu tương ứng với một phiên truy cập website. Mục tiêu là sử dụng các đặc trưng hành vi và thông tin của phiên truy cập để dự đoán phiên đó có phát sinh mua hàng hay không.

## 2. Dataset

### 2.1. Thông tin bộ dữ liệu

Tên bộ dữ liệu: Online Shoppers Purchasing Intention Dataset

Nguồn dữ liệu: UCI Machine Learning Repository

DOI: 10.24432/C5F88Q

Đơn vị quan sát: Một phiên truy cập website

Biến mục tiêu: Revenue

Dữ liệu ban đầu gồm:

- 12.330 phiên truy cập
- 18 cột
- 17 đặc trưng đầu vào
- 1 biến mục tiêu là Revenue

### 2.2. Biến mục tiêu

Biến Revenue cho biết phiên truy cập có phát sinh mua hàng hay không.

- False: Không phát sinh mua hàng
- True: Có phát sinh mua hàng

Phân bố biến mục tiêu:

| Revenue | Số lượng phiên | Tỷ lệ (%) |
|---|---:|---:|
| False | 10.297 | 84,37 |
| True | 1.908 | 15,63 |

Dữ liệu có sự mất cân bằng giữa hai lớp. Vì vậy, khi xây dựng và đánh giá mô hình, không chỉ sử dụng Accuracy mà cần xem xét thêm các chỉ số phù hợp với dữ liệu mất cân bằng.

## 3. Các đặc trưng của dữ liệu

Các đặc trưng trong bộ dữ liệu gồm:

- Administrative
- Administrative_Duration
- Informational
- Informational_Duration
- ProductRelated
- ProductRelated_Duration
- BounceRates
- ExitRates
- PageValues
- SpecialDay
- Month
- OperatingSystems
- Browser
- Region
- TrafficType
- VisitorType
- Weekend

Trong đó:

- Các đặc trưng Administrative, Informational, ProductRelated thể hiện số lượng trang thuộc các nhóm nội dung mà phiên truy cập truy cập.
- Các đặc trưng có hậu tố `_Duration` thể hiện thời gian truy cập tương ứng.
- BounceRates và ExitRates thể hiện các chỉ số liên quan đến hành vi rời khỏi website.
- PageValues thể hiện giá trị trang trong phiên truy cập.
- Month, OperatingSystems, Browser, Region, TrafficType và VisitorType cung cấp thông tin về thời điểm và đặc điểm của phiên truy cập.
- Weekend cho biết phiên truy cập có diễn ra vào cuối tuần hay không.

## 4. Kiểm tra và loại bỏ bản ghi trùng

Dữ liệu ban đầu được kiểm tra các bản ghi trùng lặp trước khi thực hiện các bước xử lý tiếp theo.

Kết quả kiểm tra:

- Số dòng ban đầu: 12.330
- Số bản ghi trùng: 125
- Số dòng sau khi loại bỏ bản ghi trùng: 12.205

Các bản ghi trùng được loại bỏ bằng phương thức `drop_duplicates()` của Pandas.

Dữ liệu sau khi loại bỏ bản ghi trùng được lưu tại:

`data/processed/online_shoppers_deduplicated.csv`

## 5. Kiểm tra giá trị thiếu

Sau khi loại bỏ bản ghi trùng, dữ liệu được kiểm tra giá trị thiếu.

Kết quả:

- Tổng số giá trị thiếu: 0
- Không có đặc trưng nào chứa giá trị thiếu.

## 6. Thống kê mô tả

Dữ liệu được thực hiện thống kê mô tả nhằm kiểm tra đặc điểm phân bố của các đặc trưng số.

Các thống kê được xem xét gồm:

- Số lượng quan sát
- Giá trị trung bình
- Độ lệch chuẩn
- Giá trị nhỏ nhất
- Phân vị 25%
- Trung vị (50%)
- Phân vị 75%
- Giá trị lớn nhất

Kết quả thống kê mô tả được lưu tại:

`results/descriptive_statistics.csv`

## 7. Phân bố các biến phân loại

### 7.1. Biến Month

Phân bố số lượng phiên truy cập theo tháng:

| Month | Số lượng phiên |
|---|---:|
| May | 3.329 |
| Nov | 2.982 |
| Mar | 1.860 |
| Dec | 1.706 |
| Oct | 549 |
| Sep | 448 |
| Aug | 433 |
| Jul | 432 |
| June | 285 |
| Feb | 181 |

### 7.2. Biến VisitorType

Phân bố loại phiên truy cập:

| VisitorType | Số lượng phiên |
|---|---:|
| Returning_Visitor | 10.431 |
| New_Visitor | 1.693 |
| Other | 81 |


## 8. Mã hóa và tiền xử lý dữ liệu

Dữ liệu sau khi loại bỏ bản ghi trùng gồm 12.205 phiên truy cập và 17 đặc trưng đầu vào.

Các biến phân loại được xử lý bằng One-Hot Encoding. Đối với các đặc trưng số, phương pháp tiền xử lý được lựa chọn tùy theo mô hình:

- Logistic Regression: sử dụng StandardScaler để chuẩn hóa đặc trưng số.
- Decision Tree và Random Forest: giữ nguyên giá trị đặc trưng số bằng passthrough, không thực hiện chuẩn hóa.

Quy trình tiền xử lý được xây dựng bằng ColumnTransformer và Pipeline của Scikit-learn.

Các bước mã hóa và chuẩn hóa được tích hợp trực tiếp vào Pipeline của từng mô hình. Khi huấn luyện và tìm kiếm siêu tham số bằng GridSearchCV, các transformer được fit trên phần dữ liệu training của từng fold, không fit trên tập Validation hoặc Test.

Cách tổ chức này giúp hạn chế rò rỉ dữ liệu (Data Leakage).

Dữ liệu đầu vào trước khi đưa vào Pipeline có kích thước:

- X: 12.205 × 17
- y: 12.205 quan sát

Các biến phân loại được mã hóa bên trong Pipeline trong quá trình huấn luyện và dự đoán.



## 9. Chia dữ liệu

Dữ liệu được chia thành ba tập Train, Validation và Test theo tỷ lệ:

- Train: 70%
- Validation: 15%
- Test: 15%

Phương pháp chia dữ liệu: Stratified Split nhằm duy trì tỷ lệ phân bố của biến mục tiêu Revenue giữa các tập.

Trong thực nghiệm nhiều random seed, các seed được sử dụng gồm 42, 21 và 7.

Kích thước các tập dữ liệu trong thực nghiệm:

| Tập dữ liệu | Số phiên truy cập | Số đặc trưng đầu vào |
|---|---:|---:|
| Train | 8.543 | 17 |
| Validation | 1.831 | 17 |
| Test | 1.831 | 17 |

Phân bố lớp trong lần thực nghiệm với seed = 42:

| Tập dữ liệu | Revenue = False | Revenue = True |
|---|---:|---:|
| Train | 7.207 (84,36%) | 1.336 (15,64%) |
| Validation | 1.545 (84,38%) | 286 (15,62%) |
| Test | 1.545 (84,38%) | 286 (15,62%) |

Kết quả phân bố lớp được lưu tại:

- `results/split_class_distribution.csv`
- `results/multi_seed/`


## 10. Quy trình tiền xử lý trong Pipeline

Đề tài sử dụng Pipeline kết hợp ColumnTransformer để thực hiện tiền xử lý dữ liệu và huấn luyện mô hình trong cùng một quy trình.

Quy trình gồm:

1. Phân chia đặc trưng số và đặc trưng phân loại.
2. Sử dụng StandardScaler cho đặc trưng số của Logistic Regression.
3. Sử dụng OneHotEncoder(handle_unknown="ignore") cho đặc trưng phân loại.
4. Đối với Decision Tree và Random Forest, đặc trưng số được giữ nguyên bằng passthrough.
5. Kết hợp bước tiền xử lý với thuật toán phân loại trong Pipeline.

GridSearchCV thực hiện huấn luyện Pipeline trên dữ liệu training. Vì vậy, các transformer chỉ được fit trên dữ liệu training của từng fold trong Cross Validation.

Tập Validation được sử dụng để lựa chọn ngưỡng quyết định. Tập Test chỉ được sử dụng để đánh giá cuối cùng, không tham gia lựa chọn ngưỡng.


## 11. Cấu trúc thư mục

Online-Shoppers-Purchase-Prediction/
│
├── data/
│   ├── raw/
│   │   └── online_shoppers_intention.csv
│   │
│   └── processed/
│       ├── online_shoppers_deduplicated.csv
│       └── online_shoppers_processed.csv
│
├── notebooks/
│   └── 01_data_preparation.ipynb
│
├── src/
│
├── results/
│   └── descriptive_statistics.csv
│
├── requirements.txt
└── README.md

## 12. Sản phẩm bàn giao

Các sản phẩm của đề tài bao gồm:

- Dữ liệu gốc của bộ dữ liệu Online Shoppers Purchasing Intention Dataset.
- Dữ liệu sau khi loại bỏ các bản ghi trùng lặp.
- Số liệu thống kê mô tả của dữ liệu.
- Notebook thực hiện quá trình tiền xử lý và phân tích dữ liệu.
- Mã nguồn và cấu trúc thư mục của dự án được lưu trữ trên GitHub.

Các tệp dữ liệu chính:

- `data/raw/online_shoppers_intention.csv`: Dữ liệu gốc.
- `data/processed/online_shoppers_deduplicated.csv`: Dữ liệu sau khi loại bỏ bản ghi trùng lặp.
- `results/descriptive_statistics.csv`: Số liệu thống kê mô tả.
- `notebooks/01_data_preparation.ipynb`: Notebook thực hiện quá trình chuẩn bị và phân tích dữ liệu.

## 13. Hướng phát triển

Trong các giai đoạn tiếp theo, đề tài có thể được phát triển theo các hướng:

- Tiếp tục tối ưu hóa các mô hình dự đoán khả năng mua hàng của phiên truy cập.
- Thử nghiệm thêm các thuật toán phân loại khác để so sánh hiệu quả.
- Cải thiện phương pháp lựa chọn ngưỡng quyết định phù hợp với mục tiêu dự đoán.
- Phát triển phần giải thích kết quả dự đoán bằng SHAP trực quan hơn.
- Xây dựng giao diện demo cho phép nhập thông tin của một phiên truy cập và nhận kết quả dự đoán.
- Bổ sung các biểu đồ trực quan để hỗ trợ phân tích hành vi của các phiên truy cập.

## 14. Mô hình đã huấn luyện

Các mô hình được lưu dưới định dạng Joblib:

- Logistic Regression: `results/models/logistic_regression.joblib`
- Decision Tree: `results/models/decision_tree.joblib`
- Random Forest: [Tải mô hình Random Forest](https://drive.google.com/file/d/1cQjjonDG5onatrZSHDvs73g3ubJbTlpX/view?usp=sharing)

**Lưu ý:** Mô hình Random Forest được lưu trữ trên Google Drive do dung lượng tệp lớn.

## 15. Kết quả huấn luyện và đánh giá mô hình

Các kết quả thực nghiệm trong giai đoạn tuần 5–7 được lưu tại thư mục `results/`:

| Tệp | Nội dung |
|---|---|
| `initial_model_results.csv` | Kết quả đánh giá ban đầu của các mô hình |
| `hyperparameter_tuning.csv` | Kết quả tìm kiếm siêu tham số |
| `optimal_thresholds.csv` | Ngưỡng quyết định tối ưu trên tập Validation |
| `test_metrics.csv` | Các chỉ số đánh giá trên tập Test |
| `experiments.csv` | Nhật ký thực nghiệm của các mô hình |
| `feature_importance.csv` | Mức độ quan trọng của các đặc trưng |
| `shap_top3_explanations.csv` | Giải thích 3 đặc trưng đóng góp chính cho từng phiên truy cập |

Các biểu đồ đánh giá và giải thích mô hình được lưu trong `results/figures/`, bao gồm ma trận nhầm lẫn, đường Precision–Recall, Feature Importance và SHAP Summary Plot.

## 16. Bằng chứng đánh giá và khả năng tái lập

### 16.1. Phân bố dữ liệu sau khi chia tập

Dữ liệu được chia theo tỷ lệ 70% Training, 15% Validation và 15% Test bằng phương pháp phân tầng (Stratified Split), với random seed = 42.

Kết quả phân bố lớp của từng tập được lưu tại:

- `results/split_class_distribution.csv`

### 16.2. Lựa chọn ngưỡng quyết định

Ngưỡng phân loại của ba mô hình Logistic Regression, Decision Tree và Random Forest được lựa chọn dựa trên đường Precision–Recall và F1-score của tập Validation. Tập Test không được sử dụng để lựa chọn ngưỡng.

Kết quả được lưu tại:

- `results/validation_threshold_results.csv`
- `results/optimal_thresholds.csv`

### 16.3. Ma trận nhầm lẫn

Các giá trị True Negative (TN), False Positive (FP), False Negative (FN) và True Positive (TP) trên tập Test được lưu tại:

- `results/confusion_matrix_values.csv`

Hình ảnh ma trận nhầm lẫn của từng mô hình nằm trong thư mục `results/figures/`.

### 16.4. Khoảng tin cậy Bootstrap 95%

Khoảng tin cậy 95% được ước lượng bằng phương pháp Bootstrap trên tập Test với 2.000 lần lặp và random seed = 42.

Kết quả được lưu tại:

- `results/test_metrics_confidence_intervals.csv`

### 16.5. Hồ sơ tái lập thực nghiệm

Các thông tin phục vụ kiểm tra và tái lập thực nghiệm được lưu trong thư mục:

`results/reproduction/`

Bao gồm:

- `environment.txt`: phiên bản Python và các thư viện sử dụng.
- `run.log`: nhật ký thực nghiệm, cấu hình chia dữ liệu, Cross Validation và Bootstrap.
- `README_reproduction.md`: hướng dẫn tái lập thực nghiệm.

Random seed được cố định bằng 42.


## 17. Thực nghiệm nhiều Random Seed

Để kiểm tra độ ổn định của mô hình và hạn chế sự phụ thuộc vào một lần chia dữ liệu duy nhất, đề tài thực hiện thực nghiệm với ba random seed:

- Seed 42
- Seed 21
- Seed 7

Các lần thực nghiệm sử dụng cùng tỷ lệ chia dữ liệu 70% Train, 15% Validation và 15% Test, đồng thời duy trì phương pháp phân tầng Stratified Split.

### 17.1. Các mô hình thực nghiệm

Ba mô hình được sử dụng:

- Logistic Regression
- Decision Tree
- Random Forest

Các mô hình được đánh giá bằng Accuracy, Precision, Recall, F1-score, ROC-AUC và PR-AUC.

### 17.2. Lựa chọn ngưỡng quyết định

Đối với từng mô hình và từng random seed, ngưỡng quyết định được lựa chọn dựa trên tập Validation thông qua đường Precision-Recall và F1-score.

Tập Test không được sử dụng để lựa chọn ngưỡng.

Ngưỡng được lựa chọn sau đó được áp dụng để phân loại trên tập Test.

Kết quả ngưỡng của từng lần thực nghiệm được lưu tại:

- `results/multi_seed/multi_seed_thresholds.csv`
- `results/multi_seed/threshold_summary.csv`

### 17.3. Kết quả thực nghiệm trên ba random seed

Kết quả đánh giá trên tập Test của từng mô hình qua ba random seed được lưu tại:

- `results/multi_seed/multi_seed_results.csv`

Bảng tổng hợp giá trị trung bình và độ lệch chuẩn của các chỉ số đánh giá được lưu tại:

- `results/multi_seed/three_seed_summary.csv`

Các chỉ số được tổng hợp gồm Accuracy, Precision, Recall, F1-score, ROC-AUC và PR-AUC.

Việc xem xét giá trị trung bình và độ lệch chuẩn giúp đánh giá cả hiệu quả dự đoán và mức độ ổn định của mô hình giữa các lần chia dữ liệu.

### 17.4. Ma trận nhầm lẫn qua ba seed

Các giá trị TN, FP, FN và TP của ba mô hình trong từng lần thực nghiệm được lưu tại:

- `results/multi_seed/multi_seed_confusion_matrices.csv`

### 17.5. Giải thích mô hình bằng SHAP

Đề tài sử dụng SHAP để giải thích kết quả dự đoán của mô hình, tập trung vào Random Forest.

Các kết quả SHAP bao gồm:

- `results/shap/shap_feature_importance.png`: biểu đồ mức độ quan trọng của đặc trưng theo SHAP.
- `results/shap/shap_summary_plot.png`: biểu đồ tổng quan tác động của các đặc trưng đến dự đoán.
- `results/shap/shap_top3_session_explanations.csv`: ba đặc trưng có đóng góp nổi bật đối với từng phiên truy cập được phân tích.

SHAP hỗ trợ giải thích những đặc trưng làm tăng hoặc giảm đầu ra dự đoán của mô hình, qua đó giúp việc đánh giá kết quả có tính minh bạch hơn.

### 17.6. Hồ sơ tái lập thực nghiệm

Các thông tin phục vụ tái lập được lưu tại:

- `results/reproduction/environment.txt`: thông tin môi trường và phiên bản thư viện.
- `results/reproduction/run.log`: nhật ký thực nghiệm.
- `results/reproduction/run_multi_seed.log`: nhật ký chạy ba random seed.
- `results/reproduction/README_reproduction.md`: hướng dẫn tái lập.

Các thư viện và phiên bản được ghi nhận trong môi trường thực nghiệm gồm:

- Python 3.13.18
- Pandas 2.2.3
- NumPy 2.4.6
- Scikit-learn 1.6.1
- Joblib 1.6.0
- SHAP 0.54.1
- Matplotlib 3.10.0
- Seaborn 0.13.2

Các tệp kết quả nhiều seed, SHAP và log tái lập được đóng gói tại:

- `results/week5_7_final_evidence.zip` (nếu lưu ZIP tại thư mục results).
- `results/multi_seed/`
- `results/shap/`
- `results/reproduction/`


## 18. Demo xếp hạng Top-K phiên truy cập

Đề tài xây dựng chức năng xếp hạng các phiên truy cập theo xác suất mua hàng dự đoán từ ba mô hình:

- Logistic Regression
- Decision Tree
- Random Forest

Với mỗi mô hình, hệ thống thực hiện:

- Tính xác suất mua hàng của từng phiên truy cập trên tập Test.
- Sử dụng ngưỡng quyết định được lựa chọn từ tập Validation.
- Phân loại phiên truy cập theo ngưỡng đã lựa chọn.
- Sắp xếp các phiên theo xác suất mua hàng giảm dần.
- Trích xuất Top 10 phiên truy cập có xác suất mua hàng cao nhất.

Các thông tin được lưu trong bảng kết quả gồm mã phiên truy cập, thứ hạng, mô hình, xác suất mua hàng, ngưỡng quyết định và kết quả dự đoán.

**Kết quả được lưu tại:**

- `results/demo_topk_evidence.zip`: Gói bằng chứng kết quả Demo Top-K.
- Bên trong gói ZIP có các bảng Top 10 riêng cho từng mô hình và bảng tổng hợp.

Lưu ý: Xác suất dự đoán thể hiện mức độ đánh giá của mô hình, không đảm bảo phiên truy cập chắc chắn phát sinh mua hàng.

## 19. Giải thích mô hình bằng SHAP

Đề tài sử dụng SHAP (SHapley Additive exPlanations) để giải thích kết quả dự đoán của mô hình Random Forest, giúp xác định mức độ và chiều tác động của các đặc trưng đến khả năng mua hàng của một phiên truy cập.

### 19.1. Giải thích toàn cục (Global SHAP)

Phân tích Global SHAP được sử dụng để đánh giá mức độ ảnh hưởng của các đặc trưng trên toàn bộ tập dữ liệu được giải thích.

Kết quả cho thấy `PageValues` là đặc trưng có mức độ ảnh hưởng lớn nhất đến đầu ra mô hình. Các đặc trưng tiếp theo gồm `ExitRates`, `Month_Nov`, `ProductRelated_Duration` và `BounceRates`.

Các kết quả được lưu tại:

- `results/shap/shap_global_summary.png`
- `results/shap/shap_global_importance.png`
- `results/shap/shap_global_importance.csv`

### 19.2. Giải thích cục bộ (Local SHAP)

SHAP Waterfall được sử dụng để giải thích đóng góp của các đặc trưng đối với từng phiên truy cập cụ thể.

Ba phiên truy cập được lựa chọn để minh họa gồm:

- Session 0: xác suất dự đoán mua hàng khoảng 0.003.
- Session 9: xác suất dự đoán mua hàng khoảng 0.917.
- Session 15: xác suất dự đoán mua hàng khoảng 0.560.

Các biểu đồ Waterfall thể hiện những đặc trưng làm tăng hoặc giảm đầu ra dự đoán của mô hình.

Các tệp được lưu tại:

- `results/shap/waterfall/waterfall_session_0.png`
- `results/shap/waterfall/waterfall_session_9.png`
- `results/shap/waterfall/waterfall_session_15.png`

### 19.3. Kết quả giải thích Top-3

Bảng `shap_top3_session_explanations.csv` lưu ba đặc trưng có đóng góp nổi bật đối với từng phiên truy cập được phân tích, cùng giá trị SHAP và chiều tác động.

Qua đó, hệ thống không chỉ đưa ra xác suất dự đoán mà còn hỗ trợ giải thích những yếu tố ảnh hưởng đến kết quả.

