from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Student Performance Data Mining Testbed",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Buat dashboard memenuhi lebar halaman dan sembunyikan header/footer bawaan Streamlit.
st.markdown(
    """
    <style>
    .block-container {padding: 0 !important; max-width: 100% !important;}
    header[data-testid="stHeader"] {display: none;}
    footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_FILE = Path(__file__).parent / "dashboard" / "student-performance-dashboard.html"

# Naikkan angka height jika tampilan dashboard terpotong di layar kamu.
components.html(HTML_FILE.read_text(encoding="utf-8"), height=1700, scrolling=True)
