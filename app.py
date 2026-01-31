import streamlit as st
from whisper_pipeline import start_whisper_transcription

st.title("Audio to Text POC – Open Source (Whisper)")

if st.button("Start Transcription"):
    with st.spinner("Listening..."):
        transcript = start_whisper_transcription()
    st.text_area("Transcription Output", transcript, height=200)
