import streamlit as st
from groq import Groq
import time

# ============================================
# GROQ API KEY
# ============================================

import os
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="CyberShield AI",
    page_icon="🛡️",
    layout="wide"
)

# ============================================
# CUSTOM CSS
# ============================================

st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #020617, #0f172a, #111827);
    color: white;
}

/* Hide Streamlit Branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Main Title */
.main-title {
    font-size: 64px;
    font-weight: 800;
    text-align: center;
    color: #00ffd5;
    text-shadow: 0px 0px 30px #00ffd5;
    margin-top: 10px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #9ca3af;
    font-size: 20px;
    margin-bottom: 40px;
}

/* Cards */
.cyber-card {
    background: rgba(15, 23, 42, 0.75);
    border: 1px solid rgba(0,255,213,0.15);
    border-radius: 22px;
    padding: 25px;
    backdrop-filter: blur(10px);
    box-shadow: 0px 0px 25px rgba(0,255,213,0.08);
}

/* Text Area */
textarea {
    background-color: #020617 !important;
    color: #00ffd5 !important;
    border-radius: 16px !important;
    border: 1px solid #00ffd5 !important;
    font-size: 16px !important;
}

/* Button */
.stButton>button {
    width: 100%;
    background: linear-gradient(90deg, #00ffd5, #00c2ff);
    color: black;
    border: none;
    border-radius: 14px;
    padding: 14px;
    font-size: 20px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.02);
    box-shadow: 0px 0px 20px #00ffd5;
}

/* Result Box */
.result-box {
    background: #0f172a;
    border-left: 5px solid #00ffd5;
    padding: 25px;
    border-radius: 16px;
    color: white;
    line-height: 1.8;
    box-shadow: 0px 0px 25px rgba(0,255,213,0.1);
}

/* Footer */
.footer {
    text-align: center;
    color: gray;
    margin-top: 40px;
    font-size: 14px;
}

/* Metrics */
.metric-card {
    background: rgba(15, 23, 42, 0.9);
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    border: 1px solid rgba(0,255,213,0.15);
    box-shadow: 0px 0px 15px rgba(0,255,213,0.08);
}

.metric-title {
    color: #9ca3af;
    font-size: 16px;
}

.metric-value {
    color: #00ffd5;
    font-size: 28px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# ============================================
# HEADER
# ============================================

st.markdown(
    '<div class="main-title">CyberShield AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI Powered Cybersecurity Threat Intelligence Platform</div>',
    unsafe_allow_html=True
)

# ============================================
# SIDEBAR
# ============================================

with st.sidebar:

    st.title("⚡ Threat Controls")

    analysis_type = st.selectbox(
        "Select Threat Type",
        [
            "Automatic Detection",
            "URL Analysis",
            "SQL Injection",
            "XSS Detection",
            "Payload Analysis",
            "Log Analysis"
        ]
    )

    threat_level = st.select_slider(
        "Detection Sensitivity",
        options=["Low", "Medium", "High", "Critical"],
        value="High"
    )

    st.markdown("---")

    st.markdown("### 🛡️ Supported Threats")

    st.write("✔ SQL Injection")
    st.write("✔ Cross Site Scripting")
    st.write("✔ Phishing URLs")
    st.write("✔ Malware Payloads")
    st.write("✔ Log Analysis")

    st.markdown("---")

    st.markdown("### 🤖 AI Model")
    st.success("Groq Llama 3.1 Active")

# ============================================
# DASHBOARD METRICS
# ============================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">Threat Detection</div>
        <div class="metric-value">ACTIVE</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">AI Status</div>
        <div class="metric-value">ONLINE</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">Security Mode</div>
        <div class="metric-value">HIGH</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">Threat Engine</div>
        <div class="metric-value">READY</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ============================================
# MAIN INPUT SECTION
# ============================================

left, right = st.columns([2,1])

with left:

    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)

    st.subheader("🔍 Threat Intelligence Input")

    user_input = st.text_area(
        "Enter suspicious URL, payload, SQL query, XSS script, or logs:",
        height=300,
        placeholder="""
Examples:

<script>alert('Hacked')</script>

' OR 1=1 --

http://paypal-login-security.xyz

Suspicious server logs...
"""
    )

    analyze = st.button("🚀 Analyze Cyber Threat")

    st.markdown('</div>', unsafe_allow_html=True)

with right:

    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)

    st.subheader("📊 Live Threat Feed")

    st.error("CRITICAL • SQL Injection Attempt")
    st.warning("HIGH • Phishing URL Detected")
    st.info("MEDIUM • Suspicious Payload")
    st.success("LOW • Normal Traffic")

    st.markdown("---")

    st.subheader("🧠 AI Recommendations")

    st.write("""
- Enable WAF
- Use Input Validation
- Sanitize User Data
- Monitor Logs
- Update Security Rules
""")

    st.markdown('</div>', unsafe_allow_html=True)

# ============================================
# ANALYSIS
# ============================================

if analyze:

    if user_input.strip() == "":
        st.warning("Please enter suspicious input.")
    else:

        prompt = f"""
        You are an expert cybersecurity analyst.

        Threat Type:
        {analysis_type}

        Detection Sensitivity:
        {threat_level}

        Analyze the following cybersecurity input:

        {user_input}

        Provide:
        1. Whether it is malicious or safe
        2. Attack type
        3. Risk level
        4. Technical explanation
        5. Possible impact
        6. Prevention methods
        7. Recommended security practices

        Make the response detailed and professional.
        """

        try:

            progress = st.progress(0)

            for i in range(100):
                time.sleep(0.01)
                progress.progress(i + 1)

            with st.spinner("Analyzing Cyber Threat Intelligence..."):

                completion = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )

                result = completion.choices[0].message.content

                st.markdown("## 🔍 Threat Analysis Result")

                st.markdown(
                    f'<div class="result-box">{result}</div>',
                    unsafe_allow_html=True
                )

        except Exception as e:
            st.error(f"Error: {e}")

# ============================================
# FOOTER
# ============================================

st.markdown(
    '<div class="footer">CyberShield AI • Powered by Streamlit + Groq + LLM Threat Intelligence</div>',
    unsafe_allow_html=True
)