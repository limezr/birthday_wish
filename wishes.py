import base64
import streamlit as st
from pathlib import Path


#функція повертає 
def get_base64_image(image_path: str) -> str:
  with open(image_path, "rb") as f:
    return base64.b64encode(f.read()).decode()  


bg_base64 = get_base64_image("images/background.jpg")

background_style = f"""
<style>
[data-testid="stApp"] {{
    background-image: url("data:image/jpeg;base64,{bg_base64}");
    background-size: cover;
    background-position: center;
}}
</style>
"""


def load_css(file_path):
  with open (file_path) as f:
    st.html(f"<style>{f.read()}</style>")

css_file = Path("style.css")
load_css(css_file)


if "show_bday" not in st.session_state:
  st.session_state.show_bday = False



st.header("Hey, you've got a message!", key ="header")
if st.button("Clik here!", key ="button_1_style"):
  st.session_state.show_bday = True
#   st.header("Are you ready???")
#   st.session_state.show_bday = False
#   if st.button("YES!"):
#     st.session_state.show_bday = True
  st.balloons()

if st.session_state.show_bday:
  st.markdown(background_style, unsafe_allow_html=True)
  st.header("Happy birthday!!!")
  st.image("images/cake.png", width=390)
    