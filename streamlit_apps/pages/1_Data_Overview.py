import streamlit as st
from streamlit_apps.common.loaders import load_parquet

st.title("Data Overview")
tab1, tab2 = st.tabs(["Fraud", "Intrusion Detection"])

with tab1:
    df = load_parquet("fraud_sample.parquet")
    st.write("Shape:", df.shape)
    st.dataframe(df.head(20))
    st.bar_chart(df["hour"].value_counts().sort_index())

with tab2:
    df = load_parquet("ids_sample.parquet")
    st.write("Shape:", df.shape)
    st.dataframe(df.head(20))
    st.bar_chart(df["label"].value_counts())