import streamlit as st

envelope_page = st.Page(
    "pages/envelope_page.py",
    title="Envelope",
    default=True
)

quizz_page = st.Page("pages/quizz.py", title="Quiz")
wishes_page = st.Page("pages/wishes.py", title="Wishes")
congratulations_page = st.Page(
    "pages/congratulations.py",
    title="Congratulations"
)

pg = st.navigation(
    [envelope_page, quizz_page, wishes_page, congratulations_page],
    position="hidden"
)

pg.run()