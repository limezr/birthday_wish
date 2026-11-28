import base64
from pathlib import Path
import streamlit as st


def get_base64_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def apply_css(file_path: Path, bg_b64: str) -> None:
    css = file_path.read_text(encoding="utf-8").replace("{{BG_B64}}", bg_b64)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


bg_base64 = get_base64_image("images/background_page_2.png")
apply_css(Path("style.css"), bg_base64)

img_b64 = get_base64_image("images/envelope.png")

st.html(
    f"""
    <div class="envelope">
        <img src="data:image/png;base64,{img_b64}" alt="Envelope" />
    </div>
    """
)