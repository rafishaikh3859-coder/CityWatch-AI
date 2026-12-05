import streamlit as st

st.set_page_config(
    page_title="CityWatch AI",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ CityWatch AI")

st.subheader("Smart CCTV Event Analysis System")

st.success("System initialized successfully!")

st.sidebar.title("Navigation")

st.sidebar.radio(
    "Select Module",
    ["Dashboard", "Event Analysis",
     "Event Records", "Reports"]
)

st.info("Welcome to CityWatch AI")