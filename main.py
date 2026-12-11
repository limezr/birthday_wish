import streamlit as st

wishes_page = st.Page("pages/1_wishes.py", title="Wishes")
gallery_page = st.Page("pages/2_gallery_page.py", title="Gallery")
envelope_page = st.Page(
    "pages/3_envelope_page.py",
    title="Envelope",
    default=True
)

quizz_page = st.Page("pages/4_quizz.py", title="Quiz")
congratulations_page = st.Page("pages/5_congratulations_page.py", title="Congratulations")

pg = st.navigation(
[wishes_page, gallery_page, envelope_page, quizz_page, congratulations_page], #position="hidden"
 )

pg.run()