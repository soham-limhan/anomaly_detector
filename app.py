import streamlit as st
import pandas as pd
from detector import run_detection
from visualizer import plot_trend_with_anomalies

st.set_page_config(page_title="Anomaly Detector", layout="wide")
st.title("CSV and Excel Anomaly Detector")

uploaded_file = st.file_uploader("Upload your file",type=["csv","xlsx"])

if uploaded_file:
    if uploaded_file.name.endswith(".csv"):
        df=pd.read_csv(uploaded_file)
    elif uploaded_file.name.endswith(".xlsx"):
        df=pd.read_excel(uploaded_file)
    st.write("### Preview",df.head())

    all_cols = df.columns.tolist()
    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    x_col = st.selectbox("Select Date / X-axis column", all_cols)
    y_col = st.selectbox("Select Value column to analyze", numeric_cols)

    
    method = st.radio("Detection Method", ["Z-Score", "IQR", "Isolation Forest"])

    if st.button("Run Detection"):
        result_df = run_detection(df.copy(), y_col, method)

        
        fig = plot_trend_with_anomalies(result_df, x_col, y_col)
        st.plotly_chart(fig, use_container_width=True)

        
        anomalies = result_df[result_df["is_anomaly"] == True]
        st.write(f"### ⚠️ {len(anomalies)} Anomalies Detected")
        st.dataframe(anomalies[[x_col, y_col]])