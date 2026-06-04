# 🌐 A to Z Forward — Logistics Website

A production-grade logistics company website with an **AI-powered chatbot (ZAX)** built with Streamlit + Groq.

## Features

- **Full website** — Hero, Stats, Services, Why Us, Process, Quote Form, Contact, Footer
- **AI Chatbot (ZAX)** — Powered by Groq (`llama-3.3-70b`), handles:
  - Shipment tracking inquiries
  - Quote collection
  - Service information
  - Document requirements
  - Contact & support
- **Dark theme** — Professional orange + dark palette with custom fonts
- **Quote Request Form** — Collects full shipment details
- **Contact Form** — Direct message to the team
- **Deployed** on Streamlit Community Cloud

## Project Structure

```
atoz-forward/
├── app.py                       # Main Streamlit app
├── requirements.txt
├── .env.example
├── .gitignore
├── .streamlit/
│   ├── config.toml              # Dark theme config
│   └── secrets.toml             # API keys (do NOT commit)
└── components/
    ├── styles.py                # All CSS
    ├── sections.py              # HTML sections (hero, services, etc.)
    └── chatbot.py               # AI chatbot logic + Groq integration
```

## Local Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Get your Groq API key (free)

Go to https://console.groq.com → Create API Key

### 3. Set API key

```bash
cp .env.example .env
# Edit .env and add your GROQ_API_KEY
```

Or create `.streamlit/secrets.toml`:
```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

### 4. Run

```bash
streamlit run app.py
```

---

## Deploy to Streamlit Community Cloud

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "A to Z Forward logistics website"
git remote add origin https://github.com/yourusername/atoz-forward.git
git push -u origin main
```

> ⚠️ Make sure `.streamlit/secrets.toml` and `.env` are in `.gitignore` (already done)

### Step 2: Deploy

1. Go to **[share.streamlit.io](https://share.streamlit.io)**
2. Click **"New app"**
3. Connect your GitHub repository
4. Set **Main file path**: `app.py`
5. Click **"Advanced settings"** → **"Secrets"**
6. Add:
```toml
GROQ_API_KEY = "your_groq_api_key_here"
```
7. Click **Deploy** 🚀

Your site will be live at:
`https://yourusername-atoz-forward-app-xxxx.streamlit.app`

---

## Customization

### Update company details
Edit `components/chatbot.py` → `SYSTEM_PROMPT` section with real:
- Phone number
- Email address
- Physical address
- Services and pricing

### Update stats & content
Edit `components/sections.py` → `get_stats()` and service cards

### Change colors
Edit `components/styles.py` → `:root` CSS variables:
```css
--orange: #F97316;   /* primary accent */
--dark: #060810;     /* background */
```

---

## Tech Stack

| Layer | Tool |
|---|---|
| Framework | Streamlit |
| LLM | Groq (`llama-3.3-70b-versatile`) |
| Fonts | Barlow Condensed + Barlow (Google Fonts) |
| Deployment | Streamlit Community Cloud |
