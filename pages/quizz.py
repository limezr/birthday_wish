import streamlit as st
from pathlib import Path
import background_decode as bd

BASE_DIR = Path(__file__).parent.parent #визначення локальної папки



bg_base64 = bd.get_base64_image(BASE_DIR / "images" / "background.svg")
bd.apply_css(BASE_DIR / "style.css", bg_base64)



if "start quizz" not in st.session_state:
  st.session_state.show_quizz = False

if "option selected" not in st.session_state:
  st.session_state.show_next_option = False


questions = {
  "colors": ["blue", "pink", "red"],
  "movie": ["Ave Maria", "The Godfather", "The Hunger Games: Catching Fire"],
  "music": ["Mitski", "Olivia Rodrigo", "Billie Eilish"]
}

if st.button("Click here!", key ="button"):
  st.session_state.show_quizz = True

if st.session_state.show_quizz:
    with st.form("quizz_form"):
        color = st.radio("Choose your fav color", questions["colors"])
        movie = st.radio("Choose your fav movie", questions["movie"])
        music = st.radio("Choose your fav music", questions["music"])

        submitted = st.form_submit_button("Submit")
        if submitted:
            st.success(f"Your choices: {color}, {movie}, {music}")