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
img_b64 = get_base64_image(BASE_DIR / "images" / "envelope.svg")
img_b64_1 = get_base64_image(BASE_DIR / "images" / "stars.svg")

if st.button("Click here!", key="button"):
    st.switch_page("pages/3_congratulations_page.py")

st.html(
    f"""
    <div class="envelope">
        <img src="data:image/svg+xml;base64,{img_b64}" alt="Envelope" />
    </div>
    <div class="stars">
        <img src="data:image/svg+xml;base64,{img_b64_1}" alt="Stars" />
    </div>
    """
)


