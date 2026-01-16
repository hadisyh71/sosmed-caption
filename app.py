import streamlit as st
import base64
from groq import Groq

# --- KONFIGURASI ---
st.set_page_config(page_title="Viral Sosmed Content AI", page_icon="📱", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #111827; color: #F3F4F6; }
    h1 { color: #EC4899; }
    .stButton>button { background: linear-gradient(90deg, #EC4899, #8B5CF6); color: white; width: 100%; border:none;}
    </style>
""", unsafe_allow_html=True)

# --- API KEY ---
api_key = st.secrets.get("GROQ_API_KEY")
if not api_key:
    with st.sidebar:
        api_key = st.text_input("Groq API Key:", type="password")

def encode_image(image_file):
    return base64.b64encode(image_file.getvalue()).decode('utf-8')

# --- MAIN APP ---
st.title("📱 Viral Content Generator")
st.caption("Upload produk/foto, AI akan buatkan caption & script viral.")

col1, col2 = st.columns(2)
with col1:
    platform = st.selectbox("Platform:", ("Instagram Caption", "TikTok Script", "Twitter Thread", "Facebook Ads"))
with col2:
    tone = st.selectbox("Gaya Bahasa:", ("Viral & Seru (Gen Z)", "Profesional & Elegan", "Hard Selling (Promo)", "Storytelling (Emosional)"))

extra_info = st.text_input("Info Tambahan (Harga/Promo/Fitur Unggulan):")
uploaded_file = st.file_uploader("Upload Foto Produk", type=['jpg', 'png', 'jpeg'])

if st.button("✨ Buat Konten") and uploaded_file:
    if not api_key:
        st.error("Masukkan API Key dulu!"); st.stop()

    client = Groq(api_key=api_key)
    
    col_img, col_txt = st.columns([1,2])
    with col_img:
        st.image(uploaded_file, caption="Preview", use_container_width=True)

    with col_txt:
        with st.spinner("Meracik kata-kata viral..."):
            try:
                base64_image = encode_image(uploaded_file)
                
                prompt = f"""
                Act as a Social Media Expert.
                Target Platform: {platform}.
                Tone: {tone}.
                Extra Info to include: {extra_info}.
                Language: Indonesian (Gaul & Natural).
                
                Task: Look at the image and write a highly engaging content/caption. Use emojis and hashtags.
                """

                chat_completion = client.chat.completions.create(
                    messages=[
                        {
                            "role": "user",
                            "content": [
                                {"type": "text", "text": prompt},
                                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}},
                            ],
                        }
                    ],
                    model="llama-3.2-11b-vision-preview",
                )
                
                st.subheader("Hasil Konten:")
                st.text_area("Copy Text:", value=chat_completion.choices[0].message.content, height=400)
                
            except Exception as e:
                st.error(f"Error: {e}")
