import streamlit as st
from pathlib import Path
import base64

BASE_DIR = Path(__file__).parent #визначення локальної папки

def get_base64_image(image_path: Path) -> str:
    return base64.b64encode(image_path.read_bytes()).decode("utf-8")


def apply_css(css_path: Path, bg_b64: str) -> None:
    css = css_path.read_text(encoding="utf-8")
    css = css.replace("{{BG_B64}}", bg_b64)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


bg_base64 = get_base64_image(BASE_DIR / "images" / "background.svg")
apply_css(BASE_DIR / "style.css", bg_base64)



if "start quizz" not in st.session_state:
  st.session_state.show_quizz = False

if "option selected" not in st.session_state:
  st.session_state.show_next_option = False


questions = {
  "Choose your fav color": ["blue", "pink", "red"],
  "Choose your favorite movie": []

}
if st.button("Click here!", key ="quizz_button"):
  st.session_state.show_quizz = True
  colore = st.radio()


