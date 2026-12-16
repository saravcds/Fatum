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

---

## Maya v2 (test agent)

`app_v2.py` is the new version of the page. It runs on the ElevenLabs test agent
"Maya TEST - Papiamento" (`agent_4801m9ydec13eht82r530hpa2pdr`), while `app.py`
stays on the live POC agent and is unchanged.

What's new in v2:
- Voice widget and chat both use the test agent (Papiamentu, Dutch, English).
- Chat now starts the conversation properly (`conversation_initiation_client_data`)
  and sends text as `user_message`, so Maya greets you and answers typed messages.
- Maya's greeting comes from the agent itself, and voice tags like `[happy]` are
  hidden in the chat bubbles.
- Maya's photo is loaded from `assets/maya.png` instead of a huge inline string.
- The agent can be switched without a code change by setting `MAYA_AGENT_ID` in
  Streamlit secrets.

Run it locally with `streamlit run app_v2.py`. To deploy it next to the POC on
Streamlit Cloud, create a second app from this repo with main file `app_v2.py`.

---

## Live avatar (both pages)

`app.py` and `app_v2.py` now share one page, `maya_page.py`, and only differ in
agent id and labels. Maya's photo is "alive":
- Her eyes blink every few seconds and her head sways slightly.
- During a voice call her mouth opens and closes with the agent's actual audio
  volume, and a ring pulses around her while she speaks.
- In chat her mouth moves for a moment after each reply.

The voice call uses the ElevenLabs JS SDK (`@elevenlabs/client`, loaded from
jsDelivr) instead of the widget orb, because the widget doesn't tell the page when
Maya is speaking. If the SDK can't load, the page falls back to the widget orb.

---

## 3D Maya (v2 only)

`app_v2.py` shows a 3D talking head instead of the photo (`render(..., avatar_3d=...)`).
- Library: [TalkingHead](https://github.com/met4citizen/TalkingHead) (MIT) on three.js,
  both loaded from jsDelivr. She blinks, looks around and keeps eye contact on her own.
- Lips: [HeadAudio](https://github.com/met4citizen/HeadAudio) (MIT) listens to the
  ElevenLabs SDK's output audio and picks a mouth shape (viseme) for each sound, the
  same approach as the "Ava" demo. If it can't start, a simpler frequency-band method
  is used. Either way it follows the sound, so it works for Papiamentu, Dutch and English.
- Model: `static/maya3d.glb`, made from TalkingHead's CC0 "mpfb" avatar (MakeHuman),
  recoloured (warmer skin and hair, grey-blue top) and compressed from 37 MB to 4.5 MB.
  Streamlit serves it from `app/static/` (`enableStaticServing` in `.streamlit/config.toml`).
  Any GLB with a Mixamo-style rig plus ARKit and Oculus viseme blend shapes can replace it.
- If WebGL or the model fails to load, the animated photo is shown instead.
- **Demo face:** v2 currently uses `static/maya3d-demo.glb`, the Ready Player Me
  "brunette" avatar shipped with TalkingHead (the face used by the Ava and HeadAudio
  demos), with glasses and a grey-blue blazer over a white shirt (outfit texture
  repainted), shown head-and-shoulders in a light circle like the original photo. It is licensed **CC BY-NC 4.0, non-commercial only**. Switch v2 back
  to `app/static/maya3d.glb` (CC0) or a commercially licensed model before any client or
  public launch.
