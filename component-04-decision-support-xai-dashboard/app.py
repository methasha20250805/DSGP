import streamlit as st

st.set_page_config(
    page_title="Tea Harvest XAI Decision-Support Dashboard",
    layout="wide",
)

# Main Topic
st.title("Weather-Driven Tea Harvest XAI Decision-Support Dashboard")

# Sidebar Navigation / Filters
st.sidebar.header("Navigation")
section = st.sidebar.radio(
    "Sections",
    [
        "Overview & Yield Prediction",
        "Weather Trends",
        "XAI (SHAP) Explanations",
        "Model Evaluation",
    ],
)

st.sidebar.header("Filters")
region = st.sidebar.selectbox(
    "Region",
    [
        "Nuwara Eliya",
        "Kandy",
        "Badulla",
        "Ratnapura",
        "Galle",
        "Matara",
        "Kegalle",
    ],
)
horizon = st.sidebar.selectbox("Forecast Horizon", ["Next Month"])

# Home Page Content (Plain Text Blueprint)
if section == "Overview & Yield Prediction":
    st.subheader("Overview & Yield Prediction")
    st.write(f"Selected Region: {region}")
    st.write(f"Forecast Horizon: {horizon}")
    st.write("Last Updated: Placeholder")

    st.write("Key Performance Indicators:")
    st.write("- Predicted Tea Harvest Yield")
    st.write("- Weather Forecast Summary (Rainfall and Temperature)")
    st.write("- Model Reliability Snapshot (MAE, R²)")

    st.write("Main Sections:")
    st.write("- Main Harvest Trend (Historical and Forecast)")
    st.write("- Top XAI (SHAP) Drivers Summary")
    st.write("- Decision Notes for Estate Planning")

elif section == "Weather Trends":
    st.subheader("Weather Trends")
    st.write(f"Selected Region: {region}")


elif section == "XAI (SHAP) Explanations":
    st.subheader("XAI (SHAP) Explanations")
    st.write(f"Selected Region: {region}")

elif section == "Model Evaluation":
    st.subheader("Model Evaluation")
    st.write(f"Selected Region: {region}")