import streamlit as st

st.set_page_config(page_title="RiskOps", layout="wide")
st.title("RiskOps – FinCrime & Cyber Portfolio")

st.markdown("""
Welcome! Use the left sidebar to open a page.
This app will evolve weekly as you implement ingestion, features, models, and triage.
""")

st.sidebar.success("Pick a page above.")