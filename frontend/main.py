
import streamlit as st
import requests
import pandas as pd

st.title('Medical Data Extraction')

options = ['prescription', 'patient_details']

st.markdown('##### Select Document Type')
selected_option = st.selectbox(label='', options=options,label_visibility="collapsed")

st.markdown('##### Upload the Medical Document')
file_upload = st.file_uploader("", type=["pdf"], label_visibility="collapsed",accept_multiple_files=False)

submit = st.button('Upload the Medical Document')

if file_upload and submit:

    files = {'file': file_upload.getvalue()}

    data = {'file_format':selected_option}

    response = requests.post('http://127.0.0.1:8000/post_doc', files=files, data=data)

    if response.status_code == 200:
        st.dataframe(
            pd.DataFrame([response.json()]),
            use_container_width= True,hide_index = True)