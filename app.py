import streamlit as st
import pandas as pd
from utils.data_analyzer import analyze_data
from utils.insight_generator import generate_insights

st.set_page_config(page_title="Executive Insight Agent", layout="wide")

st.title("📊 Executive Insight Agent")
st.subheader("Transform Data into Decisions")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.success("Dataset Loaded")
    st.dataframe(df.head())

    col1, col2 = st.columns(2)
    col1.metric("Rows", len(df))
    col2.metric("Columns", len(df.columns))

    if st.button("Generate Executive Insights"):
        analysis = analyze_data(df)
        insights = generate_insights(df, analysis)
        st.markdown(insights)
