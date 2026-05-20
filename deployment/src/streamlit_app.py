import streamlit as st
import prediction

st.set_page_config(
    page_title='PREDICTION STUDENT DEPRESSION',
    layout='wide',
    initial_sidebar_state='expanded'
)

prediction.run()

