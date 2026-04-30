import streamlit as st
import qrcode
from PIL import Image
import io

# 1. Premium Page Config
st.set_page_config(
    page_title="QR Studio Pro | Enterprise",
    page_icon="💎",
    layout="centered"
)

# 2. Advanced Motion & Glassmorphism CSS
st.markdown("""
    <style>
    /* Dynamic Mesh Gradient Background Animation */
    .stApp {
        background: linear-gradient(-45deg, #0f172a, #1e1b4b, #1e293b, #020617);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
    }

    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Ultra Glass Card with Motion */
    .premium-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 30px;
        padding: 40px;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
        transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    .premium-card:hover {
        transform: scale(1.01);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }

    /* Animated Header */
    .shiny-text {
        background: linear-gradient(to right, #60a5fa, #a78bfa, #f472b6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 2.5em;
        text-align: center;
        margin-bottom: 5px;
    }

    /* Button Motion */
    .stButton>button {
        background: linear-gradient(90deg, #3b82f6, #8b5cf6) !important;
        color: white !important;
        border: none !important;
        border-radius: 15px !important;
        padding: 15px !important;
        font-weight: bold !important;
        transition: all 0.3s ease !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .stButton>button:hover {
        box-shadow: 0 0 20px rgba(59, 130, 246, 0.6) !important;
        transform: translateY(-2px) !important;
    }

    /* Footer Pulse */
    .footer-text {
        text-align: center;
        color: rgba(255, 255, 255, 0.4);
        font-size: 0.85em;
        margin-top: 50px;
        animation: pulse 3s infinite;
    }

    @keyframes pulse {
        0% { opacity: 0.4; }
        50% { opacity: 0.8; }
        100% { opacity: 0.4; }
    }
    </style>
""", unsafe_allow_html=True)

# 3. Header Section
st.markdown("<div class='shiny-text'>PREMIUM QR STUDIO</div>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8; margin-bottom: 30px;'>Next-Gen QR Solutions for App Innovation Technologies</p>", unsafe_allow_html=True)

# 4. Interactive Glass Container
st.markdown('<div class="premium-card">', unsafe_allow_html=True)

# Modern Input Section
url = st.text_input("🔗 ENTER TARGET URL", placeholder="https://linkedin.com/in/kanish")

st.markdown("<br>", unsafe_allow_html=True)

# Minimalist Customization Grid
c1, c2 = st.columns(2)
with c1:
    st.write("🎨 **Pattern Theme**")
    # Fixed accessibility error by adding label and visibility='collapsed'
    fill = st.color_picker("Pattern Color", "#0a0a0a", key="fill", label_visibility="collapsed")
with c2:
    st.write("🖼️ **Background**")
    # Fixed accessibility error by adding label and visibility='collapsed'
    back = st.color_picker("Background Color", "#ffffff", key="back", label_visibility="collapsed")

st.markdown("<br>", unsafe_allow_html=True)
border = st.slider("BORDER THICKNESS", 1, 10, 4)

# 5. Dynamic Logic & Smooth Preview
if url:
    st.markdown("<hr style='border: 0.5px solid rgba(255,255,255,0.1)'>", unsafe_allow_html=True)
    
    # QR Generation
    qr = qrcode.QRCode(version=1, border=border)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color=fill, back_color=back)
    
    # Image buffer processing
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()
    
    # Centered Preview with Motion
    col_l, col_m, col_r = st.columns([1, 2, 1])
    with col_m:
        # Changed to width='stretch' to avoid future deprecation warnings
        st.image(byte_im, use_container_width=True)
        st.download_button(
            label="🚀 DOWNLOAD PREMIUM QR",
            data=byte_im,
            file_name="kanish_enterprise_qr.png",
            mime="image/png"
        )
else:
    st.markdown("""
        <div style='background: rgba(59, 130, 246, 0.1); border-radius: 15px; padding: 20px; text-align: center; border: 1px dashed #3b82f6;'>
            <p style='color: #60a5fa; margin:0;'>✨ Waiting for your link to generate magic...</p>
        </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# 6. Pulsing Professional Footer
st.markdown(f"""
    <div class='footer-text'>
        © 2026 | Built by <b>KANISH</b> | AI & ML Trainee @ App Innovation Technologies
    </div>
""", unsafe_allow_html=True)
