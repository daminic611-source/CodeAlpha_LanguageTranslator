import streamlit as st
from deep_translator import GoogleTranslator

st.title("🌍 Language Translator")

text = st.text_area("Enter Text")

source = st.selectbox(
    "Source Language",
    ["english", "hindi", "marathi", "french", "spanish"]
)

target = st.selectbox(
    "Target Language",
    ["english", "hindi", "marathi", "french", "spanish"]
)

if st.button("Translate"):
    translated = GoogleTranslator(
        source=source,
        target=target
    ).translate(text)

    st.success("Translated Text")

    st.write(translated)

    st.code(translated)