import base64
from pathlib import Path
import streamlit as st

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

with st.container(key="friend_photos"):
    st.image(BASE_DIR / "images" / "friend's_photos.png")
    with st.container(key="brthd_text"):
        st.image(BASE_DIR / "images" / "happy_birthday_text.png")

st.balloons()

