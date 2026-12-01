import streamlit as st
import pages.background_decode as bd

envelope_page = st.Page(
    "pages/envelope_page.py", title="Envelope", default=True
)
quizz_page = st.Page("pages/quizz.py", title="Quiz")
wishes_page = st.Page("pages/wishes.py", title="Wishes")
background_decode_page = st.Page("pages/background_decode.py", title="Background Decode")

st.session_state.quizz_page = quizz_page
st.session_state.wishes_page = wishes_page
st.session_state.background_decode_page = background_decode_page

pg = st.navigation([envelope_page, quizz_page, wishes_page, background_decode_page], position = "hidden")
pg.run()