import base64
import streamlit as st
from pathlib import Path
import background_decode as bd

BASE_DIR = Path(__file__).resolve().parent.parent

bg_base64 = bd.get_base64_image(BASE_DIR / "images" / "background.svg")
bd.apply_css(BASE_DIR / "style.css", bg_base64)



if "show_bday" not in st.session_state:
  st.session_state.show_bday = False



st.header("Hey, you've got a message!", key="header")
if st.button("Clik here!", key ="button"):
  st.session_state.show_bday = True
#   st.header("Are you ready???")
#   st.session_state.show_bday = False
#   if st.button("YES!"):
#     st.session_state.show_bday = True
  st.balloons()

if st.session_state.show_bday:

  st.image("images/cake.png", width=390)
    