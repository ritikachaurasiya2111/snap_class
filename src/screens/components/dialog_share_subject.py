# import streamlit as st
# import segno
# import io


# @st.dialog("Share Class Link")
# def share_subject_dialog(subject_name, subject_code):
#     app_domain = "http://localhost:8501/"
#     join_url = f"{app_domain}/?join-code={subject_code}"

#     st.header("scan to join")

#     qr = segno.make(join_url)

#     out = io.BytesIO()

#     qr.save(out, kind='pnd', scale=10, border=1)
#     col1, col2 = st.columns(2)

#     with col1:
#         st.markdown('### copy link')
#         st.code(join_url, language="text")
#         st.code(subject_code, language="text")
#         st.info('copy this link to share on Whatsapp or Email')

#     with col2:
#         st.markdown('### scan QR code')
#         st.image(out.getvalue(), use_column_width=True, caption='QRCODE for class joining ')
     

    

import streamlit as st
import segno
import io


@st.dialog("Share Class Link")
def share_subject_dialog(subject_name, subject_code):
    app_domain = "http://localhost:8501/"
    join_url = f"{app_domain}/?join-code={subject_code}"

    st.header("Scan to Join")

    qr = segno.make(join_url)

    out = io.BytesIO()
    qr.save(out, kind='png', scale=10, border=1)  # fix: 'pnd' -> 'png'
    out.seek(0)  # fix: buffer ko start pe laao

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('### Copy Link')
        st.code(join_url, language="text")
        st.code(subject_code, language="text")
        st.info('Copy this link to share on WhatsApp or Email')

    with col2:
        st.markdown('### Scan QR Code')
        st.image(out.getvalue(), use_container_width=True, caption='QR Code for class joining')