import base64
import streamlit as st
from pathlib import Path

def get_base64_image(image_path: Path) -> str:
    path = Path(image_path)
    return base64.b64encode(path.read_bytes()).decode("utf-8")


def apply_css(css_path: Path, bg_b64: str) -> None:
    css = css_path.read_text(encoding="utf-8")
    css = css.replace("{{BG_B64}}", bg_b64)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

BASE_DIR = Path(__file__).parent.parent #визначення локальної папки


bg_base64 = get_base64_image(BASE_DIR / "images" / "background.svg")
apply_css(BASE_DIR / "style.css", bg_base64)


def hide_button():
    st.session_state.show_congratulations = False


if "show_congratulations" not in st.session_state:
  st.session_state.show_congratulations = True

if st.session_state.show_congratulations:
  with st.container(key="cat"):
      st.image(BASE_DIR / "images" / "cat.png", width=600)
  st.button("Click here!", key="button", on_click=hide_button)  
else:
  with st.container(key ="cake"):
    st.image(BASE_DIR / "images" / "cake.png", width=200)
  with st.container(key ="frame"):
    st.image(BASE_DIR / "images" / "photo_frame.svg", width=700)
  st.balloons()

