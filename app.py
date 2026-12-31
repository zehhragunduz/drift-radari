"""Drift Radarı — tanıtım sitesi ve canlı ürün demosu.
Çalıştırma: streamlit run app.py
Önkoşul: 01–08 numaralı notebook'lar çalıştırılmış olmalı (veritabanı, model ve sonuç tabloları)."""
import streamlit as st

st.set_page_config(page_title="Drift Radarı", page_icon="📡", layout="wide")

sayfalar = [
    st.Page("sayfalar/tanitim.py", title="Drift Radarı", icon="📡", default=True),
    st.Page("sayfalar/demo.py", title="Canlı demo", icon="🛰️", url_path="demo"),
]
st.navigation(sayfalar, position="hidden").run()
