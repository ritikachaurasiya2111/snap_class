import streamlit as st
from src.screens.components.header import header_home
from src.screens.components.footer import footer_home
from ui.base_layout import style_base_layout, style_background_home


def home_screen():
   

    header_home()
    style_background_home()

    style_base_layout()
    col1, col2 = st.columns(2, gap="large")

    with col1:

        st.header("I'm Student")
        st.image("student.png", width=145)
        if st.button('Student portal', type='primary',  icon=':material/arrow_outward:',icon_position='left'):
            st.session_state['login_type'] = 'student'
            st.rerun()
        
        
    with col2:
        
        st.header("I'm Teacher")
        st.image("teacher.png", width=145)
        if st.button('Teacher portal', type='primary', icon=':material/arrow_outward:',icon_position='left'):
            st.session_state['login_type'] = 'teacher'
            st.rerun()
    footer_home()
