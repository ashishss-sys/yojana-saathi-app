import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai
import time

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Yojana Saathi", page_icon="🎙️", layout="centered")

st.title("🎙️ Yojana Saathi")
st.subheader("Aapki Aawaz, Aapka Adhikaar (Voice-first Civic Tech)")

st.markdown("""
Gaon aur chhote shahron ke liye ek AI companion. Apni samasya local bhasha mein bolein, 
aur hum aapke liye sarkari shikayat aur document checklist tayar karenge.
""")

# Sidebar for API Keys (Taaki bina code badle keys daali ja sakein)
with st.sidebar:
    st.header("⚙️ Settings")
    st.info("Prototype testing ke liye apni API keys yahan daalein.")
    gemini_key = st.text_input("Gemini API Key", type="password")
    wispr_key = st.text_input("Wispr AI Key (Optional for mock)", type="password")

# API Key check validation (Hackathon rule: App should not crash without key)
if not gemini_key:
    st.warning("⚠️ API Key not set. Kripya sidebar mein Gemini API key daalein taaki AI draft bana sake.")
else:
    genai.configure(api_key=gemini_key)

st.divider()

# Core Flow: Voice Input to Complaint Draft
st.write("### 1. Apni samasya yahan bolein 🗣️")
st.info("Pichhe shor hone par shant sthan ka chunaav karein.")

# Mocking voice recording for prototype simplicity
user_audio_text = st.text_area(
    "Prototype mein voice text yahan type karke test karein (e.g., 'Mera 4 mahine se pension nahi aaya hai'):", 
    placeholder="Hindi, Bhojpuri ya local bhasha mein likhein..."
)

if st.button("Shikayat Darj Karein"):
    if not gemini_key:
        st.error("❌ Key not set. Action nahi liya ja sakta.")
    elif not user_audio_text:
        st.warning("Pehle apni samasya batayein.")
    else:
        with st.spinner("Aapki aawaz ko process kiya ja raha hai..."):
            time.sleep(2) # Simulating Wispr AI processing delay
            st.success("✅ Aawaz successfully samajh li gayi (Powered by Wispr AI).")
            
            with st.spinner("Sarkari draft aur document list tayar ki ja rahi hai..."):
                try:
                    # AI Prompt
                    model = genai.GenerativeModel('gemini-1.5-flash')
                    prompt = f"""
                    You are 'Yojana Saathi', an empathetic AI assistant for Indian rural citizens.
                    User problem: {user_audio_text}
                    
                    Please provide:
                    1. A warm, empathetic acknowledgement (in Hindi/Hinglish).
                    2. A list of 3-4 required documents.
                    3. A formal official complaint letter drafted in formal Hindi for the relevant department (like UP Jansunwai or CPGRAMS).
                    """
                    response = model.generate_content(prompt)
                    
                    st.write("### 2. Aapka Official Draft aur Details 📄")
                    st.markdown(response.text)
                    
                    st.info("🚀 **Next Step:** Yojana Saathi will now guide you to upload these documents to the official portal.")
                except Exception as e:
                    st.error(f"Error generating draft: {e}")

st.divider()
st.caption("Built for Scaler x Wispr AI Hackathon | End-to-end core flow prototype")
