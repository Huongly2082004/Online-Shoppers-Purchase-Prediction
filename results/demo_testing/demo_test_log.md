# Streamlit Demo Testing Log
# Streamlit Demo Testing Log

## 1. Environment
- Python: 3.13.18
- NumPy: 2.4.6
- Pandas: 2.2.3
- Scikit-learn: 1.6.1
- Joblib: 1.6.0
- Streamlit: 1.68.0

## 2. Model
- Model: Random Forest Pipeline
- Input features: 17
- Decision threshold: 0.3233

## 3. Test case
- Test type: Manual functional testing
- Input: One simulated e-commerce session
- Month: May
- VisitorType: Returning_Visitor

## 4. Expected behavior
- Accept 17 input features.
- Return purchase probability.
- Classify the session using threshold 0.3233.
- Display prediction result and input data.

## 5. Actual result
- HTTP Status: 200
- Purchase probability: 0.33%
- Decision threshold: 32.33%
- Prediction: No purchase likelihood
- Input data displayed successfully.

## 6. Conclusion
The Streamlit application successfully loaded the Random Forest pipeline and completed a manual prediction test using one simulated session. The displayed prediction was consistent with the configured decision threshold.
