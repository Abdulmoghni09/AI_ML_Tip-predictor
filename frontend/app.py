import streamlit as st
import requests

# Page config
st.set_page_config(
    page_title="Tip Prediction App",
    page_icon="💰",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.title {
    text-align: center;
    font-size: 38px;
    font-weight: bold;
    color: #00C9A7;
}
.subtitle {
    text-align: center;
    font-size: 16px;
    color: #bbbbbb;
    margin-bottom: 30px;
}
.result-box {
    background: linear-gradient(135deg, #00C9A7, #007CF0);
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    color: white;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">💰 Tip Prediction App</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Enter details to predict tip amount</div>', unsafe_allow_html=True)

# Divider
st.divider()

# Layout
col1, col2 = st.columns(2)

with col1:
    total_bill = st.number_input("💵 Total Bill", min_value=0.0, value=100.0)
    sex = st.selectbox("👤 Gender", ["Male", "Female"])
    smoker = st.selectbox("🚬 Smoker", ["Yes", "No"])

with col2:
    day = st.selectbox("📅 Day", ["Thur", "Fri", "Sat", "Sun"])
    time = st.selectbox("⏰ Time", ["Lunch", "Dinner"])
    size = st.slider("👥 Group Size", 1, 10, 2)

# Divider
st.divider()

# Button
if st.button("🚀 Predict Tip"):
    input_data = {
        "total_bill": total_bill,
        "sex": sex,
        "smoker": smoker,
        "day": day,
        "time": time,
        "size": size
    }

    try:
        # Loading animation
        with st.spinner("Calculating tip..."):
            response = requests.post("http://127.0.0.1:5000/predict", json=input_data)

        if response.status_code == 200:
            prediction = response.json().get("prediction")

            # Result card
            st.markdown(
                f'<div class="result-box">💸 Estimated Tip: ₹ {round(prediction, 2)}</div>',
                unsafe_allow_html=True
            )

            # Progress bar effect
            st.progress(min(int(prediction), 100))

            # Fun animation
            st.balloons()

        else:
            st.error(f"Error: {response.text}")

    except Exception as e:
        st.error(f"Connection Error: {e}")

# Footer
st.markdown("""
<hr>
<p style='text-align: center; color: gray;'>
Built with ❤️ using Streamlit
</p>
""", unsafe_allow_html=True)