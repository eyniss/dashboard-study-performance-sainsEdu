from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Student Performance Data Mining Testbed",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Halaman Streamlit tidak ikut scroll. Yang scroll hanya isi dashboard di dalam iframe,
# sehingga sidebar dashboard (position: sticky) tetap menempel saat halaman digulir.
st.markdown(
    """
    <style>
    html, body, .stApp,
    [data-testid="stAppViewContainer"], [data-testid="stMain"] {overflow: hidden !important;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    [data-testid="stVerticalBlock"] {gap: 0 !important;}
    header[data-testid="stHeader"] {display: none;}
    footer {visibility: hidden;}
    iframe {height: 100vh !important; border: 0; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_FILE = Path(__file__).parent / "dashboard" / "student-performance-dashboard.html"

# Tinggi final diatur oleh CSS di atas (100vh). Angka ini hanya cadangan.
components.html(HTML_FILE.read_text(encoding="utf-8"), height=800, scrolling=True)