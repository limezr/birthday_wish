import streamlit as st

wishes_page = st.Page("pages/1_wishes.py", title="Wishes", default=True)
envelope_page = st.Page(
    "pages/2_envelope_page.py",
    title="Envelope"
)

congratulations_page = st.Page("pages/3_congratulations_page.py", title="Congratulations")
gallery_page = st.Page("pages/5_gallery_page.py", title="Gallery")
quizz_page = st.Page("pages/4_quizz.py", title="Quiz")

pg = st.navigation(
[wishes_page, gallery_page, envelope_page, quizz_page, congratulations_page], position="hidden"
 )

pg.run()