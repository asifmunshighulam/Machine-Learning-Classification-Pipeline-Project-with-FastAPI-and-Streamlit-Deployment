import streamlit as st
import requests

st.title("ML Project Assignment")

st.write("Adult Income Prediction")
age = st.number_input("Age")
education_num = st.number_input("Education Number")
hours_per_week = st.number_input("Hours Per Week")

if st.button("Prediction"):

    url = "http://127.0.0.1:8000/pred"

    data = {
        "age": age,
        "education_num": education_num,
        "hours_per_week": hours_per_week
    }

    resp = requests.post(url, params=data)
    result = resp.json()

    if result["prediction"] == 1:
        st.success("Income > 50K")
    else:
        st.warning("Income <= 50K")