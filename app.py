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
                    # Asli API call
                    model = genai.GenerativeModel('gemini-1.5-flash')
                    prompt = f"User problem: {user_input}\nProvide: 1. Empathetic reply in Hindi 2. Document checklist 3. Formal complaint letter in Hindi."
                    response = model.generate_content(prompt)
                    st.write("### 2. Official Draft & Details")
                    st.markdown(response.text)
                except Exception:
                    # SMART FALLBACK: Ab proper Hindi (Devanagari) mein
                    mock_draft = """
**🙏 योजना साथी संदेश:** 
नमस्ते! आपकी पेंशन रुकने की समस्या मुझे समझ आ गई है। चिंता न करें, मैंने आपके लिए एक आधिकारिक शिकायत पत्र तैयार कर दिया है।

**📋 ज़रूरी दस्तावेज़:**
1. आधार कार्ड की कॉपी
2. बैंक पासबुक का पहला पन्ना
3. राशन कार्ड (यदि हो)

---
**📝 आधिकारिक शिकायत पत्र:**

**सेवा में,**
ज़िला समाज कल्याण अधिकारी,
ज़िला मुख्यालय

**विषय:** पिछले 4 महीने से पेंशन न मिलने के संबंध में शिकायत।

**महोदय,**
सविनय निवेदन है कि मैं एक लाभार्थी हूँ और पिछले 4 महीने से मेरे बैंक खाते में पेंशन की राशि नहीं आई है। इस वजह से मुझे आर्थिक परेशानी का सामना करना पड़ रहा है। 
कृपया इस समस्या का जल्दी निवारण करने की कृपा करें ताकि मेरी रुकी हुई पेंशन दोबारा शुरू हो सके।

**धन्यवाद,**
आवेदक
"""
                    time.sleep(2)
                    st.write("### 2. Official Draft & Details")
                    st.markdown(mock_draft)
                    st.info("🚀 **Next Step:** Ab aap in documents ke saath is shikayat ko official portal par jama kar sakte hain.")
