import streamlit as st
import edge_tts
import asyncio
st.title('convert text to title')
text=st.text_area('enter your text')
lang=st.selectbox('chose your language',['عربي','english'])
VOICES = {
    "عربي": {
        
        " زارية (امرأة - السعودية)": "ar-SA-ZariyahNeural",
        " جمال (رجل - مصر)":         "ar-EG-ShakirNeural",
        " سلمى (امرأة - مصر)":       "ar-EG-SalmaNeural",
    },
    "english": {
        " غاي (رجل - أمريكا)":       "en-US-GuyNeural",
        " جيني (امرأة - أمريكا)":    "en-US-JennyNeural",
        " رايان (رجل - بريطانيا)":   "en-GB-RyanNeural",
        " ليبرا (امرأة - بريطانيا)": "en-GB-LibbyNeural",
    }}
voice_label = st.selectbox('chose the voice',list(VOICES[lang].keys()))

voice_id = VOICES[lang][voice_label]

async def generate_audio(text,voice):
    communicate = edge_tts.communicate(text=text , voice=voice)
    audio_chunck = []
    async for chunck in communicate.stream():
        if chunck['type'] == 'audio':
            audio_chunck.append(chunck['data'])
    return b"".join(audio_chunck)   

if st.button('convert'):
    if not text:
        st.warning('write your text first')
    else:
        audio_bytes = asyncio.run(generate_audio(text,voice_id))
        st.audio(audio_bytes, formal='audio/mp3')