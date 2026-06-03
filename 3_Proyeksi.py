import streamlit as st
import plotly.graph_objects as go

st.set_page_config(page_title="ActuWise | Proyeksi", page_icon="📈", layout="wide")
st.title("📈 Proyeksi Mortalitas")
st.caption("🔒 Login untuk akses")

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

with st.sidebar:
    if not st.session_state.logged_in:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if username == "user1" and password == "123":
                st.session_state.logged_in = True
                st.rerun()
        st.caption("user1 / 123")
    else:
        st.success("Welcome!")
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.rerun()

if st.session_state.logged_in:
    years = st.slider("Proyeksi (tahun)", 5, 50, 20)
    scenario = st.selectbox("Skenario", ["Normal", "Optimis", "Pesimis"])
    ages = list(range(101))
    current = [0.002 if a<30 else 0.005 if a<50 else 0.016 if a<70 else 0.1 for a in ages]
    factor = 0.98 if scenario == "Optimis" else 1.02 if scenario == "Pesimis" else 1.0
    projected = [c * (factor ** (years/10)) for c in current]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=ages, y=current, name='Saat Ini', line=dict(color="#839958", width=3)))
    fig.add_trace(go.Scatter(x=ages, y=projected, name=f'{years} tahun lagi', line=dict(color="#D3968C", width=3, dash='dash')))
    st.plotly_chart(fig)

st.page_link("ActuWise.py", label="← Kembali")
