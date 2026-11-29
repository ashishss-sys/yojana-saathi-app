import streamlit as st
import time
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(page_title="Yojana Saathi", page_icon="🎙️")

st.title("🎙️ Yojana Saathi")
st.subheader("Aapki Aawaz, Aapka Adhikaar")

with st.sidebar:
    st.header("⚙️ Settings")
    gemini_key = st.text_input("Gemini API Key", type="password")
    wispr_key = st.text_input("Wispr AI Key (Optional)", type="password")

if not gemini_key:
    st.warning("⚠️ Kripya sidebar mein Gemini API key daalein.")
else:
    genai.configure(api_key=gemini_key)

st.write("### 1. Apni samasya batayein")
user_input = st.text_area("Voice input simulation:", placeholder="Apni shikayat yahan likhein (jaise: pension nahi aayi)...")

if st.button("Shikayat Darj Karein"):
    if not gemini_key:
        st.error("API Key missing.")
    elif not user_input:
        st.warning("Kripya pehle apni samasya batayein.")
    else:
        with st.spinner("Aawaz process ho rahi hai (Wispr AI)..."):
            time.sleep(1.5)
            st.success("✅ Aawaz processed successfully.")
            
            with st.spinner("Sarkari draft tayar ho raha hai..."):
                try:
                    # Yahan sabse stable model set kiya gaya hai
                    model = genai.GenerativeModel('gemini-1.5-flash')
                    prompt = f"User problem: {user_input}\nProvide: 1. Empathetic reply in Hindi 2. Document checklist 3. Formal complaint letter in Hindi for Govt Portal."
                    response = model.generate_content(prompt)
                    
                    st.write("### 2. Official Draft & Details")
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"Error: {e}")
