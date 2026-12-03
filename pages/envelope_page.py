from pathlib import Path
import streamlit as st
import background_decode as bd

BASE_DIR = Path(__file__).resolve().parent.parent

bg_base64 = bd.get_base64_image(BASE_DIR / "images" / "background.svg")
bd.apply_css(BASE_DIR / "style.css", bg_base64)
img_b64 = bd.get_base64_image(BASE_DIR / "images" / "envelope.svg")

if st.button("Click here!", key="button"):
    pass
#   st.switch_page(st.session_state.quizz_page)

st.html(
    f"""
    <div class="envelope">
        <img src="data:image/svg+xml;base64,{img_b64}" alt="Envelope" />
    </div>
    """
)
