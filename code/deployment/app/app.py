import os
import requests
import streamlit as st


API_URL = os.getenv("API_URL", "http://api:8000")

st.set_page_config(page_title="Sentiment App", page_icon="🤖")
st.title("Sentiment Analysis")
st.caption("Powered by Hugging Face + FastAPI")


with st.form("predict_form"):
    text = st.text_area("Enter text", height=150)
    submitted = st.form_submit_button("Predict")


placeholder = st.empty()

if submitted:
    if not text.strip():
        st.warning("Please enter some text")
    else:
        try:
            response = requests.post(f"{API_URL}/predict", json={"text": text}, timeout=30)
            response.raise_for_status()
            data = response.json()
            label = data.get("label", "?")
            score = float(data.get("score", 0.0))
            st.success(f"Prediction: {label} (confidence {score:.3f})")
        except Exception as e:
            st.error(f"Request failed: {e}")


