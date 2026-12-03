import streamlit as st
from pathlib import Path
import background_decode as bd

BASE_DIR = Path(__file__).parent.parent #визначення локальної папки


bg_base64 = bd.get_base64_image(BASE_DIR / "images" / "background.svg")
bd.apply_css(BASE_DIR / "style.css", bg_base64)


if "show_congratulations" not in st.session_state:
  st.session_state.show_congratulations = False

if st.button("Click here!", key ="button"):
  st.session_state.show_congratulations = True

if st.session_state.show_congratulations:
  with st.container(key ="cake"):
    st.image(BASE_DIR / "images" / "cake.png", width=221)
  with st.container(key ="frame"):
    st.image(BASE_DIR / "images" / "photo_frame.svg", width=310)
  st.balloons()
