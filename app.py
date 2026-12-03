import streamlit as st
import joblib
import re

st.set_page_config(
    page_title="Scam Alert",
    page_icon="🛡️"
)

def clean_text(text):
    text = text.lower()
    text = re.sub(r'https?://\S+|\[link\]', ' URLTOKEN ', text)
    text = re.sub(r'(?:rs\.?|₹)\s*[\d,]+', ' MONEYTOKEN ', text)
    text = re.sub(r'\b\d{10}\b|\[phone\]', ' PHONETOKEN ', text)
    text = re.sub(r'\b\d+\b|\[otp\]', ' CODETOKEN ', text)
    return text

st.markdown("""
<style>
.stButton > button {
    width: 100%;
    height: 60px;
    border-radius: 15px;
    font-size: 22px;
    font-weight: bold;
    background-color: #801C40;
    color: white;
}
.stTextArea textarea {
    font-size: 20px;
    border-radius: 15px;
    background-color: white;
    border: 2px solid #D8A5B5;
}
.stMarkdown p {
    font-size: 19px;
}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "home"

# HOME PAGE

if st.session_state.page == "home":

    st.markdown("""
    <div style="
        background: linear-gradient(135deg,#801C40,#B84C70);
        padding: 45px;
        border-radius: 25px;
        text-align: center;
    ">
        <h1 style="color:white;font-size:45px;">
            🛡️ SCAM ALERT
        </h1>
        <h3 style="color:#FFD2B8;">
            Smart Protection for Seniors
        </h3>
        <p style="color:white;">
            Think Before You Click
        </p>
    </div>
    """, unsafe_allow_html=True)

    

    st.markdown("""
    <div style="
        background:#FADBC8;
        padding:30px;
        border-radius:20px;
        text-align:center;
    ">
        <h3 style="color:#801C40;">DEVELOPED BY</h3>
       <h2>👤 MUHAMMED SHAMEEM A</h2>
<h2>👤 SURAIF AA</h2>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.write(
        "An intelligent scam detection system designed "
        "to help senior citizens stay safe from digital fraud."
    )

    if st.button("Get Started →"):
        st.session_state.page = "detect"
        st.rerun()

# SCAM DETECTION PAGE

else:

    if st.button("← Back to Home"):
        st.session_state.page = "home"
        st.rerun()

    st.markdown("""
    <div style="
        background:linear-gradient(135deg,#801C40,#B84C70);
        padding:30px;
        border-radius:20px;
        text-align:center;
    ">
        <h1 style="color:white;">🛡️ SCAM ALERT</h1>
        <p style="color:#FFD2B8;">Think Before You Click</p>
    </div>
    """, unsafe_allow_html=True)

    model = joblib.load("scam_model.pkl")

    st.write("")
    st.info("Protect yourself from fraudulent SMS messages.")

    message = st.text_area(
        "📩 Enter your SMS message",
        placeholder="Paste your suspicious message here...",
        height=150
    )

    scam_clues = [
        "share otp",
        "send otp",
        "share your otp",
        "send your otp",
        "verify kyc",
        "update kyc",
        "account blocked",
        "claim your prize",
        "share bank details"
    ]

    if st.button("🔍 Check Message"):
        if not message.strip():
            st.warning("Please enter a message.")
        else:
            index = list(model.classes_).index("spam")
            probability = model.predict_proba([message])[0][index]

            suspicious = any(
                clue in message.lower()
                for clue in scam_clues
            )

            if probability >= 0.3 or suspicious:
                st.error("⚠️ WARNING: Possible Scam!")
                st.write("❌ Do not click any links.")
                st.write("❌ Do not share your OTP.")
                st.write("❌ Do not share bank details.")
                st.write("👨‍👩‍👧 Ask a trusted family member.")
                st.write("ശ്രദ്ധിക്കുക! ഇത് ഒരു തട്ടിപ്പ് സന്ദേശമായിരിക്കാം.")
                st.write("OTP പങ്കുവയ്ക്കുകയോ സംശയമുള്ള ലിങ്കുകളിൽ ക്ലിക്ക് ചെയ്യുകയോ ചെയ്യരുത്.")
            else:
                st.warning("No obvious scam detected.")
                st.write("Always verify the sender.")
                st.write("Never share your OTP with anyone.")

    st.divider()
    st.caption("Developed by MUHAMMED SHAMEEM A & SURAIF AA")
    st.caption("AI predictions may not always be correct.")
