# Guardian Group — AI Voice Advisor POC

Bilingual (Dutch / English) voice insurance advisor powered by Claude + ElevenLabs.

---

## Quick Deploy — Streamlit Cloud (free, 5 minutes)

### Step 1 — Push to GitHub
1. Create a new **private** repository on github.com
2. Upload these files:
   - `app.py`
   - `requirements.txt`
   - `.streamlit/config.toml`
   - ⚠️ Do NOT upload `.streamlit/secrets.toml` (has your keys)

### Step 2 — Deploy on Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click **New app** → select your repo → `app.py` → **Deploy**

### Step 3 — Add API keys (secrets)
In Streamlit Cloud dashboard → your app → **Settings** → **Secrets**, paste:
```toml
ANTHROPIC_API_KEY = "sk-ant-your-key-here"
ELEVENLABS_API_KEY = "your-elevenlabs-key-here"
```

Done! Your app will be live at `https://your-app.streamlit.app`

---

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open http://localhost:8501 and paste your keys in the sidebar.

---

## API Keys

| Service | Where to get it | Cost |
|---|---|---|
| Anthropic | console.anthropic.com | Pay per use (~$0.003/msg) |
| ElevenLabs | elevenlabs.io | Free tier: 10k chars/month |

---

## Features
- 🎙️ Speech-to-Text via browser Web Speech API (Chrome/Edge)
- 🔊 Text-to-Speech via ElevenLabs Sarah (natural Dutch + English)
- 🤖 AI advisor via Claude Sonnet 4.6
- 🌐 Bilingual: Nederlands / English
- 🛡️ Guardian Group Fatum branding
- 📱 Mobile-friendly layout

## Products covered
- MotorGuard, HomeGuard, TravelGuard (online)
- Life Insurance, Health / MediFlex Basic, Pension (via office)

## Notes
- STT works best in **Chrome or Edge** (not Firefox/Safari)
- For production: proxy ElevenLabs calls through your own backend
- ElevenLabs Voice ID used: `EXAVITQu4vr4xnSDxMaL` (Sarah)
