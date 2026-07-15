import streamlit as st
import crypto_utils as crypto

# --- Page Config & Theme Settings ---
st.set_page_config(
    page_title="QuantumCrypt v2.1",
    page_icon="🔒",
    layout="centered"
)

# Custom Cyberpunk/Dark styling injected into the webpage
st.markdown("""
    <style>
    .stApp {
        background-color: #0d131a;
    }
    h1 {
        color: #00f0ff !important;
        font-family: 'Consolas', monospace;
        letter-spacing: 2px;
    }
    .stTextArea label, .stTextInput label {
        color: #e2f1f5 !important;
        font-family: 'Consolas', monospace;
        font-weight: bold;
    }
    div.stButton > button {
        background-color: #141e29;
        color: #e2f1f5;
        border: 1px solid #00f0ff;
        font-family: 'Consolas', monospace;
        width: 100%;
        padding: 10px;
        transition: all 0.3s;
    }
    div.stButton > button:hover {
        background-color: #00f0ff;
        color: #0d131a;
        border: 1px solid #00f0ff;
    }
    .result-box-enc {
        border: 1px solid #ff3366;
        padding: 15px;
        background-color: #141e29;
        border-radius: 4px;
        color: #e2f1f5;
        font-family: 'Consolas', monospace;
    }
    .result-box-dec {
        border: 1px solid #39ff14;
        padding: 15px;
        background-color: #141e29;
        border-radius: 4px;
        color: #e2f1f5;
        font-family: 'Consolas', monospace;
    }
    </style>
""", unsafe_allow_html=True)

# --- Title Header ---
st.title("TEXT ENCRYPTION")
st.markdown("<p style='color:#627d98; font-family:Consolas;'>[=] Premium Encryption Terminal Console</p>", unsafe_allow_html=True)

# --- Operational Container ---
with st.container():
    # Text Inputs
    text_data = st.text_area("Enter Text Payload Directly:", height=150)
    secret_key = st.text_input("Enter Secret Key:", type="password")
    
    st.write("") # Spacer
    
    # Layout Columns for side-by-side buttons
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Encrypt Selection"):
            if text_data:
                encrypted_result = crypto.encrypt_text(text_data, secret_key)
                st.write("")
                st.markdown("<p style='color:#ff3366; font-weight:bold; font-family:Consolas;'>ENCRYPTED OUTPUT:</p>", unsafe_allow_html=True)
                st.markdown(f"<div class='result-box-enc'>{encrypted_result}</div>", unsafe_allow_html=True)
            else:
                st.warning("Input text buffer is empty.")
                
    with col2:
        if st.button("Decrypt Selection"):
            if text_data:
                decrypted_result = crypto.decrypt_text(text_data, secret_key)
                st.write("")
                if "ERROR:" in decrypted_result:
                    st.markdown("<p style='color:#ff3366; font-weight:bold; font-family:Consolas;'>DECRYPT ERROR:</p>", unsafe_allow_html=True)
                    st.markdown(f"<div class='result-box-enc'>{decrypted_result}</div>", unsafe_allow_html=True)
                else:
                    st.markdown("<p style='color:#39ff14; font-weight:bold; font-family:Consolas;'>DECRYPTED OUTPUT:</p>", unsafe_allow_html=True)
                    st.markdown(f"<div class='result-box-dec'>{decrypted_result}</div>", unsafe_allow_html=True)
            else:
                st.warning("Cipher input buffer is empty.")