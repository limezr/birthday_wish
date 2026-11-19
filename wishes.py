import streamlit as st

st.header("Happy birthday!!!")
st.image("images/cake.png", width = 381, )

if st.button("Press Me!") == True:
    st.balloons()