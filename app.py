import streamlit as st
from src.predict import predict

st.title("❤️ Heart Disease Prediction")

st.write("Enter patient information.")

age = st.number_input("Age", value=40)
sex = st.selectbox("Sex", ["Female", "Male"])
sex = 1 if sex == "Male" else 0

cp = st.selectbox("Chest Pain", [0, 1, 2, 3])

trestbps = st.number_input("Blood Pressure", value=120)

chol = st.number_input("Cholesterol", value=200)

fbs = st.selectbox("Fasting Blood Sugar", [0, 1])

restecg = st.selectbox("Rest ECG", [0, 1, 2])

thalach = st.number_input("Maximum Heart Rate", value=150)

exang = st.selectbox("Exercise Angina", [0, 1])

oldpeak = st.number_input("Oldpeak", value=1.0)

slope = st.selectbox("Slope", [0, 1, 2])

ca = st.selectbox("Major Vessels", [0, 1, 2, 3])

thal = st.selectbox("Thal", [0, 1, 2, 3])

if st.button("Predict"):

    patient = [
        age,
        sex,
        cp,
        trestbps,
        chol,
        fbs,
        restecg,
        thalach,
        exang,
        oldpeak,
        slope,
        ca,
        thal
    ]

    prediction, probability = predict(patient)

    if prediction[0] == 1:
        st.error("Heart Disease Detected")
    else:
        st.success("No Heart Disease")

    st.write(
        f"Probability: {probability[0][1]*100:.2f}%"
    )