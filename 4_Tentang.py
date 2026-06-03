import streamlit as st

st.set_page_config(page_title="ActuWise | Tentang", page_icon="🍃", layout="wide")
st.title("🍃 Tentang ActuWise")

col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    ### 🎯 Apa Itu ActuWise?
    Dashboard aktuaria untuk menghitung premi, mortalitas, dan proyeksi.
    ### ✨ Fitur
    - Kalkulator Premi (GRATIS)
    - Dashboard Mortalitas (Login)
    - Proyeksi Masa Depan (Login)
    """)
with col2:
    st.markdown("""
    ### 🔐 Akun Demo
    | Username | Password |
    |----------|----------|
    | user1 | 123 |
    ### 📊 Sumber Data
    Tabel Mortalita Simulasi · Tingkat bunga 5%
    """)
st.page_link("ActuWise.py", label="← Kembali ke Dashboard")
