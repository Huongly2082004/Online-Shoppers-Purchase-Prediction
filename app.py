

import os
import gdown
import joblib
import pandas as pd
import streamlit as st

# =====================================
# 1. CẤU HÌNH ỨNG DỤNG
# =====================================

st.set_page_config(
    page_title="Dự đoán khả năng mua hàng",
    page_icon="🛒",
    layout="wide"
)

THRESHOLD = 0.3233

MODEL_PATH = "random_forest.joblib"

# ID file Random Forest trên Google Drive
FILE_ID = "1cQjjonDG5onatrZSHDvs73g3ubJbTlpX"

FEATURES = [
    "Administrative",
    "Administrative_Duration",
    "Informational",
    "Informational_Duration",
    "ProductRelated",
    "ProductRelated_Duration",
    "BounceRates",
    "ExitRates",
    "PageValues",
    "SpecialDay",
    "Month",
    "OperatingSystems",
    "Browser",
    "Region",
    "TrafficType",
    "VisitorType",
    "Weekend"
]

# =====================================
# 2. TẢI MÔ HÌNH
# =====================================

@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        gdown.download(
            id=FILE_ID,
            output=MODEL_PATH,
            quiet=False
        )

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Không tìm thấy file mô hình.")

    if os.path.getsize(MODEL_PATH) == 0:
        raise ValueError("File mô hình tải về bị rỗng.")

    return joblib.load(MODEL_PATH)


try:
    model = load_model()
except Exception as e:
    st.error(f"Không thể tải mô hình: {e}")
    st.stop()


# =====================================
# 3. GIAO DIỆN
# =====================================

st.title("🛒 DỰ ĐOÁN KHẢ NĂNG MUA HÀNG")

st.write(
    "Hệ thống dự đoán khả năng mua hàng dựa trên "
    "hành vi của một phiên truy cập trong môi trường "
    "thương mại điện tử."
)

st.info(
    f"Ngưỡng quyết định Random Forest: {THRESHOLD:.4f}"
)

st.subheader("1. Nhập thông tin phiên truy cập")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        administrative = st.number_input(
            "Administrative", min_value=0, value=0
        )

        administrative_duration = st.number_input(
            "Administrative_Duration",
            min_value=0.0,
            value=0.0
        )

        informational = st.number_input(
            "Informational", min_value=0, value=0
        )

        informational_duration = st.number_input(
            "Informational_Duration",
            min_value=0.0,
            value=0.0
        )

        product_related = st.number_input(
            "ProductRelated", min_value=0, value=1
        )

        product_duration = st.number_input(
            "ProductRelated_Duration",
            min_value=0.0,
            value=0.0
        )

        bounce_rates = st.number_input(
            "BounceRates",
            min_value=0.0,
            max_value=1.0,
            value=0.0
        )

        exit_rates = st.number_input(
            "ExitRates",
            min_value=0.0,
            max_value=1.0,
            value=0.0
        )

        page_values = st.number_input(
            "PageValues",
            min_value=0.0,
            value=0.0
        )

    with col2:
        special_day = st.number_input(
            "SpecialDay",
            min_value=0.0,
            max_value=1.0,
            value=0.0
        )

        month = st.selectbox(
            "Month",
            [
                "Jan", "Feb", "Mar", "Apr", "May",
                "June", "Jul", "Aug", "Sep", "Oct",
                "Nov", "Dec"
            ]
        )

        operating_systems = st.selectbox(
            "OperatingSystems", list(range(1, 9))
        )

        browser = st.selectbox(
            "Browser", list(range(1, 14))
        )

        region = st.selectbox(
            "Region", list(range(1, 10))
        )

        traffic_type = st.selectbox(
            "TrafficType", list(range(1, 21))
        )

        visitor_type = st.selectbox(
            "VisitorType",
            ["Returning_Visitor", "New_Visitor", "Other"]
        )

        weekend = st.selectbox(
            "Weekend", [False, True]
        )

    submitted = st.form_submit_button(
        "DỰ ĐOÁN KHẢ NĂNG MUA HÀNG"
    )


# =====================================
# 4. DỰ ĐOÁN
# =====================================

if submitted:

    input_data = pd.DataFrame([{
        "Administrative": administrative,
        "Administrative_Duration": administrative_duration,
        "Informational": informational,
        "Informational_Duration": informational_duration,
        "ProductRelated": product_related,
        "ProductRelated_Duration": product_duration,
        "BounceRates": bounce_rates,
        "ExitRates": exit_rates,
        "PageValues": page_values,
        "SpecialDay": special_day,
        "Month": month,
        "OperatingSystems": operating_systems,
        "Browser": browser,
        "Region": region,
        "TrafficType": traffic_type,
        "VisitorType": visitor_type,
        "Weekend": weekend
    }], columns=FEATURES)

    try:
        probability = model.predict_proba(input_data)[0, 1]
        prediction = int(probability >= THRESHOLD)

        st.subheader("2. Kết quả dự đoán")

        st.metric(
            "Xác suất mua hàng",
            f"{probability * 100:.2f}%"
        )

        st.progress(float(probability))

        if prediction == 1:
            st.success(
                "KẾT LUẬN: PHIÊN TRUY CẬP CÓ KHẢ NĂNG MUA HÀNG"
            )
        else:
            st.warning(
                "KẾT LUẬN: PHIÊN TRUY CẬP KHÔNG CÓ KHẢ NĂNG MUA HÀNG"
            )

        st.write(
            f"Ngưỡng quyết định đang sử dụng: {THRESHOLD:.4f}"
        )

        st.subheader("3. Dữ liệu đầu vào")
        st.dataframe(input_data, use_container_width=True)

    except Exception as e:
        st.error(f"Lỗi khi thực hiện dự đoán: {e}")
