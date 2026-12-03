import base64
import streamlit as st
from pathlib import Path
import background_decode as bd

BASE_DIR = Path(__file__).resolve().parent.parent

bg_base64 = bd.get_base64_image(BASE_DIR / "images" / "background.svg")
bd.apply_css(BASE_DIR / "style.css", bg_base64)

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
  # st.switch_page(st.session_state.envelope_page)
  

    