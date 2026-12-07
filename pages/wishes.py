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

BASE_DIR = Path(__file__).resolve().parent.parent

bg_base64 = get_base64_image(BASE_DIR / "images" / "background.svg")
apply_css(BASE_DIR / "style.css", bg_base64)

if "show_bday" not in st.session_state:
  st.session_state.show_bday = False

message_1 = "Hey, you've got"
message_2 = "a message!"
st.markdown(
    f"<div class='message_1'>{message_1}</div>",
    unsafe_allow_html=True
)
st.markdown(
    f"<div class='message_2'>{message_2}</div>",
    unsafe_allow_html=True
)

if st.button("Click here!", key ="button"):
  st.session_state.show_bday = True
  st.switch_page("pages/envelope_page.py")
  

    