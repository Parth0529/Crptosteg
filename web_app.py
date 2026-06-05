import streamlit as st
from PIL import Image
import encrypt
import decrypt
from Crypto.Hash import SHA256
import os
import base64

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Cyber Steganography", layout="wide")

# ---------------- BACKGROUND IMAGE ----------------
def get_base64(img_path):
    with open(img_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

bg_img = get_base64("background.jpg")

# ---------------- CLEAN MODERN CSS ----------------
st.markdown(f"""
<style>

/* FONT */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

.stApp {{
    background: url("data:image/jpg;base64,{bg_img}") no-repeat center center fixed;
    background-size: cover;
    font-family: 'Inter', sans-serif;
    color: white;
}}

/* DARK OVERLAY */
.stApp::before {{
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(0, 0, 0, 0.75);
    z-index: -1;
}}

/* CARD */
.card {{
    background: rgba(255,255,255,0.06);
    border-radius: 15px;
    padding: 20px;
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.1);
    box-shadow: 0 8px 30px rgba(0,0,0,0.4);
}}

/* TITLE */
.title {{
    font-size: 42px;
    font-weight: 700;
    color: white;
}}

/* TEXT */
p {{
    color: #cbd5e1 !important;
}}

label {{
    color: #e2e8f0 !important;
}}

/* BUTTON */
.stButton>button {{
    background: linear-gradient(90deg,#6366f1,#3b82f6);
    color: white;
    font-weight: 600;
    border-radius: 10px;
}}

/* INPUT */
input, textarea {{
    border-radius: 10px !important;
    background: rgba(255,255,255,0.05) !important;
    color: white !important;
}}

/* HEADINGS */
h1,h2,h3 {{
    color: white !important;
}}

/* REMOVE GLOW */
* {{
    text-shadow: none !important;
}}

/* HIDE FOOTER */
#MainMenu, footer {{
    visibility: hidden;
}}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<div class="title">🔐 Secure Image Steganography</div>', unsafe_allow_html=True)
st.write("Secure Image Encryption + Hidden Data Transfer")
st.write("---")

# ---------------- LAYOUT ----------------
col1, col2 = st.columns([1.2,1], gap="large")

# ---------------- LEFT ----------------
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["🔐 Encrypt", "🔓 Decrypt"])

    # -------- ENCRYPT --------
    with tab1:
        file = st.file_uploader("Upload Image", type=["png","jpg"], key="enc_file")
        msg = st.text_area("Secret Message", key="enc_msg")
        pwd = st.text_input("Password", type="password", key="enc_pwd")

        if st.button("Encrypt", use_container_width=True, key="enc_btn"):
            if file and msg and pwd:
                key = SHA256.new(pwd.encode()).digest()
                img = Image.open(file)
                img.save("temp.png")

                encrypt.hide_text_in_image(msg, "temp.png", "encrypted.png", key)

                st.success("Encryption Complete")
                st.image("encrypted.png")

                with open("encrypted.png", "rb") as f:
                    st.download_button("⬇ Download Encrypted Image", f, "encrypted.png")

            else:
                st.error("Fill all fields")

    # -------- DECRYPT --------
    with tab2:
        file2 = st.file_uploader("Encrypted Image", type=["png","jpg"], key="dec_file")
        pwd2 = st.text_input("Password", type="password", key="dec_pwd")

        if st.button("Decrypt", use_container_width=True, key="dec_btn"):
            if file2 and pwd2:
                key = SHA256.new(pwd2.encode()).digest()
                img = Image.open(file2)
                img.save("temp2.png")

                try:
                    text = decrypt.reveal_text_from_image("temp2.png", key)
                    st.success(f"Message: {text}")
                except:
                    st.error("Wrong password or corrupted image")

            else:
                st.error("Fill all fields")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- RIGHT ----------------
with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("📊 Visual Analysis")

    if file:
        st.image(file, caption="Original Image")

    if os.path.exists("encrypted.png"):
        st.image("encrypted.png", caption="Encrypted Output")

    st.write("---")

    st.subheader("System Logs")
    st.code("""
[INFO] System Initialized
[INFO] AES Encryption Active
[READY] Awaiting Input...
""")

    st.markdown('</div>', unsafe_allow_html=True)