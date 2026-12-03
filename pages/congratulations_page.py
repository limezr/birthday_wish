import streamlit as st
from pathlib import Path
import background_decode as bd

BASE_DIR = Path(__file__).parent.parent #визначення локальної папки


bg_base64 = bd.get_base64_image(BASE_DIR / "images" / "background.svg")
bd.apply_css(BASE_DIR / "style.css", bg_base64)


if "show_congratulations" not in st.session_state:
  st.session_state.show_congratulations = False

if st.button("Click here! (the last time I promise)", key ="button"):
  st.session_state.show_congratulations = True

if st.session_state.show_congratulations:
  st.image(BASE_DIR / "images" / "cake.png", width=390)
  st.balloons()
