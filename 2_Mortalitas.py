import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="ActuWise | Mortalitas", page_icon="📊", layout="wide")
st.title("📊 Dashboard Mortalitas")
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
    ages = list(range(101))
    qx = [0.025 if a<1 else 0.0015 if a<10 else 0.0018 if a<20 else 0.0022 if a<30 else 0.003 if a<40 else 0.005 if a<50 else 0.0085 if a<60 else 0.016 if a<70 else 0.042 if a<80 else 0.105 if a<90 else 0.22 for a in ages]
    df = pd.DataFrame({'Usia': ages, 'Probabilitas Kematian': qx})
    usia_input = st.slider("Pilih Usia", 0, 100, 30)
    prob = df[df['Usia'] == usia_input]['Probabilitas Kematian'].values[0] * 100
    st.metric("Probabilitas Kematian", f"{prob:.2f}%")
    fig = px.line(df, x='Usia', y='Probabilitas Kematian', title='Kurva Mortalitas', line_shape='spline')
    fig.update_traces(line_color="#839958")
    st.plotly_chart(fig)

st.page_link("ActuWise.py", label="← Kembali")
