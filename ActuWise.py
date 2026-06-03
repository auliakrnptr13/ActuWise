import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import io
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

st.set_page_config(
    page_title="ActuWise | Dashboard Aktuaria",
    page_icon="🍃",
    layout="wide"
)
st.title("🍃 ActuWise")

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False
if 'riwayat' not in st.session_state:
    st.session_state.riwayat = []

if st.session_state.dark_mode:
    BG_COLOR = "#1a1a2e"
    CARD_COLOR = "#16213e"
    TEXT_COLOR = "#e2e2e2"
    ACCENT_COLOR = "#839958"
    SECONDARY_COLOR = "#D3968C"
    SIDEBAR_COLOR = "#0f3460"
else:
    BG_COLOR = "#F7F4D5"
    CARD_COLOR = "#FFFFFF"
    TEXT_COLOR = "#0A3323"
    ACCENT_COLOR = "#839958"
    SECONDARY_COLOR = "#D3968C"
    SIDEBAR_COLOR = "#105666"

# Toggle dark mode
with st.sidebar:
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("🌙" if not st.session_state.dark_mode else "☀️"):
            st.session_state.dark_mode = not st.session_state.dark_mode
            st.rerun()

st.markdown(f"""
<style>
    .stApp {{ background: {BG_COLOR}; }}
    [data-testid="stSidebar"] {{ background: {SIDEBAR_COLOR}; }}
    [data-testid="stSidebar"] * {{ color: {TEXT_COLOR if st.session_state.dark_mode else "#F7F4D5"} !important; }}
    .stButton > button {{ background: {ACCENT_COLOR}; color: {BG_COLOR}; border-radius: 30px; font-weight: 600; }}
    .stButton > button:hover {{ background: {SECONDARY_COLOR}; transform: translateY(-2px); }}
    h1, h2, h3, h4, h5, h6, p, label {{ color: {TEXT_COLOR} !important; }}
    [data-testid="stMetric"] {{ background: {CARD_COLOR}; border-radius: 20px; padding: 20px; }}
    [data-testid="stMetric"] label {{ color: {ACCENT_COLOR} !important; }}
    hr {{ border-color: {ACCENT_COLOR}; opacity: 0.3; }}
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown("""
    <div style="display: flex; justify-content: center; margin-bottom: 10px;">
        <svg width="80" height="80" viewBox="0 0 100 100" fill="none">
            <path d="M50 16 C34 26, 24 48, 34 74 C42 88, 58 88, 68 74 C80 56, 70 32, 50 16Z" stroke="#839958" stroke-width="2.5" fill="none"/>
            <path d="M50 16 L50 82" stroke="#839958" stroke-width="2" stroke-linecap="round"/>
            <path d="M50 34 L36 26" stroke="#839958" stroke-width="2" stroke-linecap="round"/>
            <path d="M50 50 L34 42" stroke="#839958" stroke-width="2" stroke-linecap="round"/>
            <path d="M50 66 L38 58" stroke="#839958" stroke-width="2" stroke-linecap="round"/>
            <path d="M50 34 L64 26" stroke="#839958" stroke-width="2" stroke-linecap="round"/>
            <path d="M50 50 L66 42" stroke="#839958" stroke-width="2" stroke-linecap="round"/>
            <path d="M50 66 L62 58" stroke="#839958" stroke-width="2" stroke-linecap="round"/>
        </svg>
    </div>
    """, unsafe_allow_html=True)
    st.title("🍃 ActuWise")
    st.markdown(f"<p style='text-align: center; color: {ACCENT_COLOR};'> Wise Decisions for Your Financial Future </p>", unsafe_allow_html=True)

st.markdown("---")

# ==================== SIDEBAR LOGIN ====================
with st.sidebar:
    st.markdown(f"<h2 style='text-align: center;'>🍃 ActuWise</h2>", unsafe_allow_html=True)
    st.markdown("---")
    
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    
    if not st.session_state.logged_in:
        username = st.text_input("Username", placeholder="user1")
        password = st.text_input("Password", type="password", placeholder="123")
        if st.button("Login", use_container_width=True):
            if username == "user1" and password == "123":
                st.session_state.logged_in = True
                st.rerun()
        st.caption("📝 Demo: user1 / 123")
    else:
        st.success(f"✅ Selamat datang, {username}!")
        if st.button("Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.rerun()

# ==================== KALKULATOR PREMI ====================
st.markdown(f"<h2> Kalkulator Premi</h2>", unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)
with col1:
    usia = st.number_input("Usia", 0, 100, 30)
with col2:
    gender = st.selectbox("Jenis Kelamin", ["Perempuan", "Laki-laki"])
with col3:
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
<div style="background: {CARD_COLOR}; border-radius: 20px; padding: 20px; text-align: center;">
    <h1>Rp {premi:,}</h1>
    <p>per tahun (Rp {int(premi/12):,}/bulan)</p>
</div>
""", unsafe_allow_html=True)

# Tombol simpan & PDF
if st.button("💾 Simpan ke Riwayat"):
    st.session_state.riwayat.append({"usia": usia, "gender": gender, "premi": premi, "waktu": datetime.now().strftime("%H:%M:%S")})
    st.success("✅ Tersimpan!")

# ==================== RIWAYAT ====================
with st.expander("📜 Riwayat Perhitungan"):
    if st.session_state.riwayat:
        st.dataframe(pd.DataFrame(st.session_state.riwayat))
    else:
        st.info("Belum ada riwayat")

# ==================== PERBANDINGAN PRODUK ====================
st.markdown(f"<h2>🏆 Perbandingan Produk</h2>", unsafe_allow_html=True)
produk = {"Amanah Jiwa": 1.0, "Sejahtera Plus": 0.92, "Bersama Proteksi": 1.08, "Ultimate Care": 1.15}
col1, col2 = st.columns(2)
with col1:
    p1 = st.selectbox("Produk 1", list(produk.keys()))
with col2:
    p2 = st.selectbox("Produk 2", list(produk.keys()), index=1)
premi1 = int(premi * produk[p1])
premi2 = int(premi * produk[p2])
col1, col2 = st.columns(2)
col1.metric(p1, f"Rp{premi1:,}")
col2.metric(p2, f"Rp{premi2:,}")

# ==================== TENOR COMPARISON ====================
st.markdown(f"<h2>📈 Perbandingan Tenor</h2>", unsafe_allow_html=True)
tenors = [5, 10, 15, 20, 25, 30]
premis = [premi * (0.85 if t<10 else 1.1 if t>20 else 1) for t in tenors]
st.bar_chart(pd.DataFrame({"Tenor": tenors, "Premi": premis}).set_index("Tenor"))

# ==================== KALKULATOR KEBUTUHAN ====================
st.markdown(f"<h2>📊 Kebutuhan Asuransi</h2>", unsafe_allow_html=True)
penghasilan = st.number_input("Penghasilan/bulan (Rp)", 0, 100000000, 10000000)
tanggungan = st.number_input("Tanggungan", 0, 10, 2)
if penghasilan > 0:
    kebutuhan = (penghasilan * 12 * 10) + (tanggungan * 100000000)
    st.info(f"💡 Uang pertanggungan ideal: **Rp{kebutuhan:,.0f}**")

st.markdown("---")
st.markdown(f"<p style='text-align: center;'>🍃 ActuWise | Wise Decisions for Your Financial Future</p>", unsafe_allow_html=True)
