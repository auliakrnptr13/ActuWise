import streamlit as st

st.set_page_config(page_title="ActuWise | Kalkulator", page_icon="🧮", layout="wide")
st.title("🧮 Kalkulator Premi Asuransi")
st.caption("✨ Fitur GRATIS")

col1, col2 = st.columns(2)
with col1:
    usia = st.number_input("Usia", 0, 100, 30)
    gender = st.selectbox("Jenis Kelamin", ["Perempuan", "Laki-laki"])
with col2:
    coverage = st.number_input("Pertanggungan (Rp)", 0, 1000000000, 500000000)

if usia <= 30:
    premi = 3500000
elif usia <= 40:
    premi = 5250000
elif usia <= 50:
    premi = 8750000
else:
    premi = 15000000
if gender == "Perempuan":
    premi = int(premi * 0.85)

st.markdown(f"""
<div style="background:#0A3323; border-radius:20px; padding:20px; text-align:center;">
    <h1 style="color:#F7F4D5;">Rp {premi:,}</h1>
    <p style="color:#839958;">per tahun</p>
</div>
""", unsafe_allow_html=True)
st.page_link("ActuWise.py", label="← Kembali ke Dashboard")
