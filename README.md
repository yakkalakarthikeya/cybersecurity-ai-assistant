# 🛡️ CyberShield AI — Cybersecurity Threat Intelligence Platform

<div align="center">

![CyberShield AI Banner](https://img.shields.io/badge/CyberShield-AI%20Powered-00ffd5?style=for-the-badge&logo=shield&logoColor=black)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.57.0-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLaMA%203.1-00ffd5?style=for-the-badge&logo=groq&logoColor=black)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)

<br/>

> **An AI-powered cybersecurity platform that detects, analyzes, and explains cyber threats in real time using the power of Groq's LLaMA 3.1 model.**

<br/>

[🚀 Live Demo](#-live-demo) • [✨ Features](#-features) • [🛠️ Installation](#️-installation) • [📖 Usage](#-usage) • [🤖 AI Model](#-ai-model) • [📸 Screenshots](#-screenshots) • [🤝 Contributing](#-contributing)

</div>

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [AI Model](#-ai-model)
- [Threat Detection Capabilities](#-threat-detection-capabilities)
- [Installation](#️-installation)
- [Environment Setup](#-environment-setup)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Screenshots](#-screenshots)
- [Security & Best Practices](#-security--best-practices)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

---

## 🌐 Overview

**CyberShield AI** is a next-generation, AI-driven cybersecurity threat intelligence platform built for security professionals, developers, and researchers. Powered by **Groq's ultra-fast LLaMA 3.1 inference engine**, it provides instant, detailed analysis of potential cyber threats — from SQL injections and XSS payloads to phishing URLs and malicious server logs.

Whether you're a **penetration tester**, **security researcher**, **developer**, or **student**, CyberShield AI gives you professional-grade threat intelligence at your fingertips — no expensive SIEM tools required.

---

## ✨ Features

### 🔍 Core Threat Detection
| Feature | Description |
|--------|-------------|
| 🧬 **SQL Injection Detection** | Identifies classic and advanced SQL injection patterns including UNION-based, blind, and error-based attacks |
| 🕷️ **XSS Detection** | Detects Cross-Site Scripting payloads including reflected, stored, and DOM-based XSS vectors |
| 🎣 **Phishing URL Analysis** | Analyzes suspicious URLs for phishing indicators, typosquatting, and malicious redirects |
| 💣 **Malware Payload Analysis** | Examines scripts and code snippets for malicious behavior, obfuscation, and exploit patterns |
| 📋 **Log Analysis** | Parses and evaluates server/application logs for anomalous activity and attack signatures |
| 🤖 **Automatic Detection** | AI-powered automatic classification of unknown threat inputs |

### 🎛️ Advanced Controls
- **Detection Sensitivity Levels** — Low / Medium / High / Critical
- **Real-Time Threat Feed** — Visual threat severity indicators
- **AI Recommendations Panel** — Security best practices and immediate countermeasures
- **Progress Tracking** — Visual analysis progress bar
- **Professional Dark UI** — Cyberpunk-inspired, fully responsive interface

### 📊 Dashboard Metrics
- Live Threat Detection Status
- AI Engine Online Status
- Security Mode Indicator
- Threat Engine Readiness

---

## 🛠️ Tech Stack

```
Frontend      →  Streamlit 1.57.0
AI Engine     →  Groq API (LLaMA 3.1 8B Instant)
Language      →  Python 3.8+
Styling       →  Custom CSS (Cyberpunk Dark Theme)
Deployment    →  Streamlit Cloud / Local
```

| Technology | Purpose |
|-----------|---------|
| **Streamlit** | Web application framework |
| **Groq API** | Ultra-fast LLM inference |
| **LLaMA 3.1 8B** | Core AI threat analysis model |
| **Python** | Backend logic |
| **Custom CSS** | Dark cyberpunk UI design |

---

## 🤖 AI Model

CyberShield AI uses **Meta's LLaMA 3.1 8B Instant** model, served through **Groq's blazing-fast inference API**.

### Why Groq + LLaMA 3.1?
- ⚡ **Ultra-Low Latency** — Groq's LPU delivers responses in milliseconds
- 🧠 **Deep Reasoning** — LLaMA 3.1 provides expert-level cybersecurity analysis
- 💰 **Cost Effective** — Free tier available for development and testing
- 🔒 **Secure** — API-key based authentication with no data retention

### What the AI Analyzes
For every threat input, the AI provides:
1. **Malicious / Safe Classification**
2. **Attack Type Identification**
3. **Risk Level Assessment**
4. **Technical Deep-Dive Explanation**
5. **Possible Impact Evaluation**
6. **Prevention Methods**
7. **Recommended Security Practices**

---

## 🛡️ Threat Detection Capabilities

### SQL Injection
```sql
-- Detected patterns like:
' OR 1=1 --
' UNION SELECT username, password FROM users --
'; DROP TABLE users; --
```

### Cross-Site Scripting (XSS)
```html
<!-- Detected payloads like: -->
<script>alert('XSS')</script>
<img src=x onerror=alert(document.cookie)>
javascript:eval(atob('...'))
```

### Phishing URLs
```
http://paypal-login-security.xyz
http://amazon-account-verify.ml/login
http://secure-bankofamerica.suspicious-domain.com
```

### Malware Payloads & Log Analysis
- Encoded/obfuscated scripts
- Reverse shell commands
- Suspicious HTTP request patterns
- Brute-force attack signatures
- Unauthorized access attempts

---

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- A free Groq API key → [Get it here](https://console.groq.com)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yakkalakarthikeya/cybersecurity-ai-assistant.git
cd cybersecurity-ai-assistant
```

### Step 2: Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

> ⚠️ The `requirements.txt` includes all necessary packages. Core dependencies are `streamlit` and `groq`.

---

## 🔐 Environment Setup

**Never hardcode your API key.** Follow these steps to configure it securely:

### Option 1: Using a `.env` file (Local Development)

Create a `.env` file in the project root:
```bash
GROQ_API_KEY=your_groq_api_key_here
```

Then update `app.py` to use:
```python
import os
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
```

### Option 2: Streamlit Secrets (Cloud Deployment)

Create `.streamlit/secrets.toml`:
```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

Then use in `app.py`:
```python
client = Groq(api_key=st.secrets["GROQ_API_KEY"])
```

### Option 3: System Environment Variable
```bash
# Windows
set GROQ_API_KEY=your_groq_api_key_here

# macOS / Linux
export GROQ_API_KEY=your_groq_api_key_here
```

---

## 📖 Usage

### Run the Application
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### How to Use

1. **Select Threat Type** from the sidebar (or use Automatic Detection)
2. **Set Detection Sensitivity** — Low to Critical
3. **Paste your input** in the text area:
   - Suspicious URL
   - SQL query
   - JavaScript payload
   - Server log entries
   - Any suspicious code
4. **Click "🚀 Analyze Cyber Threat"**
5. **Review the AI-generated threat report** with full technical breakdown

---

## 📁 Project Structure

```
cybersecurity-ai-assistant/
│
├── app.py                  # Main Streamlit application
├── test.py                 # SQLite database test script
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignore rules
├── .env                    # API keys (NOT committed to Git)
└── README.md               # Project documentation
```

---

## ⚙️ How It Works

```
User Input
    │
    ▼
Streamlit UI (app.py)
    │
    ├─ Threat Type Selection
    ├─ Sensitivity Level
    └─ Input Text
         │
         ▼
    Prompt Engineering
    (Constructs detailed cybersecurity analysis prompt)
         │
         ▼
    Groq API Call
    (LLaMA 3.1 8B Instant)
         │
         ▼
    AI Analysis Response
         │
         ▼
    Formatted Result Display
    ├─ Threat Classification
    ├─ Attack Type
    ├─ Risk Level
    ├─ Technical Explanation
    ├─ Impact Assessment
    └─ Prevention Recommendations
```

---

## 🔒 Security & Best Practices

- ✅ **Never commit API keys** to version control
- ✅ **Use environment variables** for all sensitive credentials
- ✅ **Add `.env` to `.gitignore`** before first commit
- ✅ **Rotate API keys** if accidentally exposed
- ✅ **Use Streamlit Secrets** for cloud deployments
- ✅ **Enable GitHub Secret Scanning** alerts on your repository

### `.gitignore` should include:
```
.env
*.db
__pycache__/
*.pyc
.streamlit/secrets.toml
venv/
```

---

## 🤝 Contributing

Contributions are welcome and appreciated! Here's how to get started:

1. **Fork** the repository
2. **Create** a feature branch
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit** your changes
   ```bash
   git commit -m "Add AmazingFeature"
   ```
4. **Push** to the branch
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open** a Pull Request

### Ideas for Contributions
- 🔍 Add more threat detection categories (CSRF, XXE, SSRF)
- 📊 Add threat history and analytics dashboard
- 🌐 Add multi-language support
- 📤 Add PDF export for threat reports
- 🔗 Integrate VirusTotal or Shodan API

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

```
MIT License — Free to use, modify, and distribute with attribution.
```

---

## 👨‍💻 Author

<div align="center">

**Yakka Karthikeya**

[![GitHub](https://img.shields.io/badge/GitHub-yakkalakarthikeya-181717?style=for-the-badge&logo=github)](https://github.com/yakkalakarthikeya)

*Building intelligent security tools for a safer digital world.*

</div>

---

## ⭐ Show Your Support

If you found this project helpful or interesting, please consider giving it a **⭐ Star** on GitHub. It motivates continued development and helps others discover the project!

---

<div align="center">

**CyberShield AI** • Powered by Streamlit + Groq + LLaMA 3.1

*Protecting the digital world, one threat at a time.* 🛡️

</div>
