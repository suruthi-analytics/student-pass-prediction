import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Student Pass/Fail Predictor",
    page_icon="🎓",
    layout="centered"
)

@st.cache_resource
def load_model():
    return joblib.load("student_pass_model.joblib")

model = load_model()

st.title("🎓 Student Pass/Fail Predictor")
st.write(
    "Enter a student's details below. The trained Decision Tree model "
    "will predict PASS or FAIL."
)
st.info(
    "Educational demo only: this model was trained on a tiny illustrative "
    "dataset. It must not be used to make real academic decisions."
)

st.subheader("Student details")
study_hours = st.slider("Study hours per day", 0, 12, 6)
attendance = st.slider("Attendance (%)", 0, 100, 80)
previous_score = st.slider("Previous score (%)", 0, 100, 75)

if st.button("Predict result", type="primary", use_container_width=True):
    input_data = pd.DataFrame(
        [[study_hours, attendance, previous_score]],
        columns=["Study_Hours", "Attendance", "Previous_Score"]
    )
    prediction = int(model.predict(input_data)[0])

    st.subheader("Prediction")
    if prediction == 1:
        st.success("Predicted result: PASS ✅")
    else:
        st.warning("Predicted result: FAIL")

    st.caption(
        "This is a demonstration prediction, not a reliable assessment "
        "of a student's actual future performance."
    )

with st.expander("About this project"):
    st.write(
        "Algorithm: Decision Tree Classifier | "
        "Library: Scikit-Learn | "
        "Inputs: study hours, attendance, previous score"
    )
