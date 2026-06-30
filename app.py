import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="AI Language Translator", page_icon="🌍")

st.title("🌍 AI Language Translator")

st.write("Translate text from one language to another.")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "German": "de",
    "French": "fr",
    "Spanish": "es"
}

source = st.selectbox("Select Source Language", list(languages.keys()))
target = st.selectbox("Select Target Language", list(languages.keys()))

text = st.text_area("Enter Text")

if st.button("Translate"):
    if text.strip() == "":
        st.warning("⚠ Please enter some text.")
    else:
        translated = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        ).translate(text)

        st.success("✅ Translation Completed!")
        st.text_area("Translated Text", translated, height=120)