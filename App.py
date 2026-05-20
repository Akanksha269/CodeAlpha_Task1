import streamlit as st
from translator import translate_text
from gtts import gTTS
import os

st.set_page_config(page_title="Translator", layout="centered")

st.title("🌍 Language Translation Tool")

# Input
text = st.text_area("Enter text to translate")

languages = {
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Telugu": "te",
    "Tamil": "ta",
    "English": "en"
}

target = st.selectbox("Select Target Language", list(languages.keys()))

if st.button("Translate"):
    if text.strip() == "":
        st.warning("Please enter some text")
    else:
        translated = translate_text(text, languages[target])

        st.success("Translated Text:")
        st.write(translated)

        # 🔊 TEXT TO SPEECH
        tts = gTTS(translated)
        audio_file = "output.mp3"
        tts.save(audio_file)

        st.audio(audio_file)

        # ⬇️ Download option
        with open(audio_file, "rb") as f:
            st.download_button(
                "Download Audio",
                f,
                file_name="translated_audio.mp3"
            )

        # cleanup
        if os.path.exists(audio_file):
            os.remove(audio_file)