# import streamlit as st

# def footer_home():
#     logo_url =  "https://i.ytimg.com/vi/PG8Ec1Q_EyQ/maxresdefault.jpg"
#     st.markdown(f"""
#          <div style="margin-top:2rem; display:fiex; gap:6px; justify-content:center; items-align:center">
#          <p style="font-weight:bold"> Created with ❤️ by </p>
#          <img src='{logo_url}' style='max-height:40px' />
#     </div>   
#                 """,unsafe_allow_html=True)

import streamlit as st

def footer_home():

    logo_url = "https://i.ytimg.com/vi/PG8Ec1Q_EyQ/maxresdefault.jpg"

    footer_html = f"""
    <div style="display:flex;justify-content:center;align-items:center;gap:8px;margin-top:20px;">
        <span style="color:white;font-size:18px;font-weight:bold;">
            Created with ❤️ by
        </span>
        <img src="{logo_url}" style="height:35px;width:auto;">
    </div>
    """

    st.markdown(footer_html, unsafe_allow_html=True)

def footer_dashboard():

    logo_url = "https://i.ytimg.com/vi/PG8Ec1Q_EyQ/maxresdefault.jpg"

    footer_html = f"""
    <div style="display:flex;justify-content:center;align-items:center;gap:8px;margin-top:20px;">
        <span style="color:black;font-size:18px;font-weight:bold;">
            Created with ❤️ by
        </span>
        <img src="{logo_url}" style="height:35px;width:auto;">
    </div>
    """

    st.markdown(footer_html, unsafe_allow_html=True)
