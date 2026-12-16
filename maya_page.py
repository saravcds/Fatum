"""Shared Maya page: Guardian Group look, live avatar, voice call and chat.

app.py (live POC agent) and app_v2.py (test agent) both call render() with their own settings.
"""
import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

_IMG_PATH = Path(__file__).parent / "assets" / "maya.png"


def agent_id_from_secrets(default_agent_id, secret_name="MAYA_AGENT_ID"):
    """Use the agent id from Streamlit secrets when set, otherwise the default."""
    try:
        return st.secrets.get(secret_name, default_agent_id)
    except Exception:  # no secrets.toml when running locally
        return default_agent_id


def lang_pill(label):
    return f'<span class="lp">{label}</span>'


def render(agent_id, lang_pills, sub_suffix="", voice_hint="Talk to Maya in Dutch or English",
           chat_placeholder="Type a message to Maya&#x2026;", avatar_3d=None):
    """avatar_3d: path of a TalkingHead-compatible GLB served by Streamlit static serving
    (for example "app/static/maya3d.glb"). When set, a 3D Maya replaces the photo;
    if WebGL or the model fails to load, the animated photo stays as a fallback."""
    MAYA_IMG = base64.b64encode(_IMG_PATH.read_bytes()).decode("ascii")
    lang_pills = "\n      ".join(lang_pill(p) for p in lang_pills)

    st.markdown("""
    <style>
      html, body, [class*="css"] { margin:0; padding:0; }
      .stApp { background: linear-gradient(160deg, #5a0035 0%, #8D0E57 55%, #b01268 100%); min-height:100vh; }
      #MainMenu, footer, header { visibility: hidden; }
      .block-container { padding: 0 !important; max-width: 480px !important; margin: 0 auto; }
    </style>
    """, unsafe_allow_html=True)

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1"/>
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
      * {{ box-sizing:border-box; margin:0; padding:0; font-family:'Inter',sans-serif; }}
      body {{ background:transparent; padding: 24px 14px 16px; }}

      .card {{
        background: white;
        border-radius: 28px;
        overflow: hidden;
        box-shadow: 0 40px 100px rgba(0,0,0,0.38);
        max-width: 450px;
        margin: 0 auto;
      }}

      /* Logo header */
      .logo-header {{
        background: #8D0E57;
        padding: 18px 28px 14px;
        text-align: center;
      }}
      .logo-header img.logo {{
        height: 48px;
        width: auto;
        display: block;
        margin: 0 auto;
        filter: brightness(0) invert(1);
      }}
      .logo-fallback {{
        color: white;
        font-size: 18px;
        font-weight: 700;
        letter-spacing: 1px;
        display: none;
      }}

      /* Status bar */
      .status-bar {{
        background: #faf0f6;
        border-bottom: 1px solid #f0dcea;
        padding: 8px 18px;
        display: flex;
        align-items: center;
        justify-content: space-between;
      }}
      .s-left {{ display:flex; align-items:center; gap:7px; font-size:12px; color:#777; font-weight:500; }}
      .pdot {{
        width:8px; height:8px; border-radius:50%; background:#22c55e; flex-shrink:0;
        animation: pg 2s infinite;
      }}
      @keyframes pg {{
        0%   {{ box-shadow: 0 0 0 0 rgba(34,197,94,.5); }}
        70%  {{ box-shadow: 0 0 0 6px rgba(34,197,94,0); }}
        100% {{ box-shadow: 0 0 0 0 rgba(34,197,94,0); }}
      }}
      .lang-pills {{ display:flex; gap:4px; }}
      .lp {{ padding:2px 9px; border-radius:10px; font-size:11px; font-weight:500; background:#f0dcea; color:#8D0E57; }}

      /* Maya section */
      .maya-section {{
        padding: 20px 24px 18px;
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
        background: linear-gradient(180deg, #fdf8fb 0%, #ffffff 100%);
      }}

      /* Maya photo */
      .maya-photo-wrap {{
        width: 150px;
        height: 150px;
        border-radius: 50%;
        overflow: hidden;
        margin-bottom: 10px;
        background: transparent;
        position: relative;
      }}
      .maya-photo-wrap img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        object-position: center top;
        display: block;
      }}

      .maya-name {{ font-size:22px; font-weight:700; color:#1a1a1a; margin-bottom:2px; letter-spacing:-0.3px; }}
      .maya-sub  {{ font-size:12px; color:#aaa; margin-bottom:16px; font-weight:400; }}

      /* ElevenLabs widget — right below name */
      .widget-wrap {{
        width: 100%;
        display: flex;
        justify-content: center;
        margin-bottom: 0;
      }}
      elevenlabs-convai {{
        --el-primary: #8D0E57 !important;
      }}

      /* How it works */
      .how {{
        background: #faf7f9;
        border-top: 1px solid #f0dcea;
        padding: 14px 18px;
      }}
      .how-title {{
        font-size:10px; font-weight:600; color:#ccc;
        text-transform:uppercase; letter-spacing:.09em;
        margin-bottom:10px; text-align:center;
      }}
      .steps {{ display:flex; justify-content:space-around; gap:6px; }}
      .step {{ flex:1; text-align:center; }}
      .step-icon {{ font-size:17px; margin-bottom:3px; }}
      .step-txt {{ font-size:11px; color:#999; line-height:1.4; }}

      /* Footer */
      .footer {{
        padding: 10px 18px;
        border-top: 1px solid #f0dcea;
        display:flex;
        align-items:center;
        justify-content:space-between;
        background: #b8b8b8;
      }}
      .footer-txt {{ font-size:11px; color:#ccc; }}
      .footer-txt a {{ color:#8D0E57; text-decoration:none; }}
      .cds {{ display:block; }}
      .cds img {{ height:19px; width:auto; display:block; filter:brightness(0) invert(1); transition:filter .2s; }}
      .cds:hover img {{ filter:brightness(0) saturate(100%) invert(39%) sepia(80%) saturate(700%) hue-rotate(195deg) brightness(105%); }}

      /* Tab Bar */
      .tab-bar {{ display:flex; border-top:1px solid #f0dcea; background:#faf7f9; }}
      .tab-btn {{
        flex:1; padding:12px 8px; border:none; background:transparent;
        font-size:13px; font-weight:600; color:#aaa; cursor:pointer;
        border-bottom:3px solid transparent; transition:all .2s;
        font-family:'Inter',sans-serif;
      }}
      .tab-btn.active {{ color:#8D0E57; border-bottom-color:#8D0E57; background:white; }}
      .tab-btn:hover:not(.active) {{ color:#c04a80; background:#fdf0f7; }}

      /* Panels */
      .panel {{ background:#faf7f9; }}
      .panel-hint {{ text-align:center; font-size:11px; color:#bbb; padding:0 16px 14px; margin:0; }}

      /* Chat */
      .chat-area {{
        padding:14px 16px 6px; min-height:190px; max-height:250px;
        overflow-y:auto; display:flex; flex-direction:column; gap:10px;
      }}
      .chat-bubble {{ display:flex; align-items:flex-end; gap:8px; max-width:88%; }}
      .maya-bubble {{ align-self:flex-start; }}
      .user-bubble {{ align-self:flex-end; flex-direction:row-reverse; }}
      .bub-avatar {{
        width:28px; height:28px; border-radius:50%;
        background:#8D0E57; color:white;
        font-size:12px; font-weight:700;
        display:flex; align-items:center; justify-content:center; flex-shrink:0;
      }}
      .user-avatar {{
        width:28px; height:28px; border-radius:50%;
        background:#555; color:white;
        font-size:12px; font-weight:700;
        display:flex; align-items:center; justify-content:center; flex-shrink:0;
      }}
      .bub-text {{
        background:white; border-radius:16px 16px 16px 4px;
        padding:9px 12px; font-size:13px; color:#222; line-height:1.45;
        box-shadow:0 1px 4px rgba(0,0,0,.07);
      }}
      .user-bubble .bub-text {{ background:#8D0E57; color:white; border-radius:16px 16px 4px 16px; }}
      .chat-footer {{ padding:10px 14px 12px; background:white; border-top:1px solid #f0dcea; }}
      .chat-input-row {{ display:flex; gap:8px; align-items:center; }}
      .chat-input {{
        flex:1; padding:10px 14px; border:1.5px solid #e8d0e0;
        border-radius:22px; font-size:13px; font-family:'Inter',sans-serif;
        outline:none; color:#222;
      }}
      .chat-input:focus {{ border-color:#8D0E57; }}
      .send-btn {{
        width:40px; height:40px; border-radius:50%;
        background:#8D0E57; color:white; border:none;
        font-size:16px; cursor:pointer; flex-shrink:0; transition:background .2s;
      }}
      .send-btn:hover {{ background:#a01468; }}
      .chat-hint {{ text-align:center; font-size:10px; color:#ccc; margin:6px 0 0; }}
      .typing-dot {{
        display:inline-block; width:6px; height:6px; border-radius:50%;
        background:#8D0E57; animation:bounce 1.2s infinite; margin:0 2px;
      }}
      .typing-dot:nth-child(2) {{ animation-delay:.2s; }}
      .typing-dot:nth-child(3) {{ animation-delay:.4s; }}
      @keyframes bounce {{
        0%,80%,100% {{ transform:translateY(0); }}
        40%          {{ transform:translateY(-6px); }}
      }}
    </style>
    </head>
    <body>

    <div class="card">

      <!-- Guardian Logo -->
      <div class="logo-header">
        <img class="logo"
          src="https://portal.myguardiangroup.com/images/lightModeLogo.webp"
          alt="Guardian Group"
          onerror="this.style.display='none'; document.getElementById('lf').style.display='block';"
        />
        <div id="lf" class="logo-fallback">GUARDIAN GROUP</div>
      </div>

      <!-- Status bar -->
      <div class="status-bar">
        <div class="s-left">
          <span class="pdot"></span>
          Online &middot; Fatum Dutch Caribbean
        </div>
        <div class="lang-pills">
          {lang_pills}
        </div>
      </div>

      <!-- Maya -->
      <div class="maya-section">

        <!-- Live avatar: the photo plus animated eyelids and mouth drawn on top -->
        <div class="avatar" id="avatar">
          <div class="avatar-inner">
            <img src="data:image/png;base64,{MAYA_IMG}" alt="Maya" />
            <div class="lid lid-l"></div>
            <div class="lid lid-r"></div>
            <div class="mouth" id="mouth"></div>
          </div>
          <div class="avatar3d" id="avatar3d"></div>
        </div>

        <div class="maya-name">Maya</div>
        <div class="maya-sub">AI Insurance Advisor &middot; Guardian Group{sub_suffix}</div>

      </div>

      <!-- Tab Bar -->
      <div class="tab-bar">
        <button class="tab-btn active" id="tab-voice" onclick="switchTab('voice')">&#127897;&#xFE0F; Talk to Maya</button>
        <button class="tab-btn" id="tab-chat" onclick="switchTab('chat')">&#128172; Start Chat</button>
      </div>

      <!-- Voice Panel -->
      <div id="panel-voice" class="panel">
        <div class="widget-wrap" id="voice-wrap" style="padding:22px 24px 10px;">
          <button class="call-btn" id="call-btn" onclick="toggleCall()">&#127897;&#xFE0F; Start talking</button>
        </div>
        <p class="panel-hint" id="voice-status">{voice_hint}</p>
      </div>

      <!-- Chat Panel -->
      <div id="panel-chat" class="panel" style="display:none;">
        <div class="chat-area" id="chat-messages">
        </div>
        <div class="chat-footer">
          <div class="chat-input-row">
            <input type="text" id="chat-input" class="chat-input"
              placeholder="{chat_placeholder}"
              onkeydown="if(event.key==='Enter')sendMsg()" />
            <button class="send-btn" onclick="sendMsg()">&#10148;</button>
          </div>
          <p class="chat-hint">Powered by ElevenLabs ConvAI &middot; Secure &amp; Private</p>
        </div>
      </div>

      <!-- How it works -->
      <div class="how">
        <div class="how-title">How it works</div>
        <div class="steps">
          <div class="step">
            <div class="step-icon">👋</div>
            <div class="step-txt">Maya asks a few simple questions</div>
          </div>
          <div class="step">
            <div class="step-icon">🎯</div>
            <div class="step-txt">Get a personal recommendation</div>
          </div>
          <div class="step">
            <div class="step-icon">📞</div>
            <div class="step-txt">Advisor follows up with your quote</div>
          </div>
        </div>
      </div>

      <!-- Footer -->
      <div class="footer">
        <div class="footer-txt">
          <a href="https://dutchcaribbeaneng.myguardiangroup.com" target="_blank">myguardiangroup.com</a>
          &nbsp;&middot; POC
        </div>
        <a href="https://www.thecdsgroups.com" target="_blank" class="cds">
          <img
            src="https://www.thecdsgroups.com/assets/cds-group-wordmark-C_n33t5F.png"
            alt="CDS Group"
            onerror="this.parentElement.innerHTML='<span style=font-size:11px;color:#8D0E57;font-weight:600>CDS Group</span>'"
          />
        </a>
      </div>

    </div>

    <script src="https://cdn.jsdelivr.net/npm/@elevenlabs/client@1.42.1/dist/lib.iife.min.js"></script>
    </body>
    </html>
    """

    # Append JavaScript block separately to avoid f-string curly-brace conflicts
    _js = """
    <script>
    function switchTab(tab) {
      document.getElementById('panel-voice').style.display = tab === 'voice' ? '' : 'none';
      document.getElementById('panel-chat').style.display  = tab === 'chat'  ? '' : 'none';
      document.getElementById('tab-voice').classList.toggle('active', tab === 'voice');
      document.getElementById('tab-chat').classList.toggle('active',  tab === 'chat');
      if (tab === 'chat') {
        setTimeout(function(){ document.getElementById('chat-input').focus(); }, 120);
        if (!ws) { showTyping(); }
        initWS();
      }
    }

    var ws = null;
    var keepAlive = null;

    function stopWS() {
      ws = null;
      if (keepAlive) { clearInterval(keepAlive); keepAlive = null; }
      removeTyping();
    }
    var EL_AGENT = "__AGENT_ID__";

    function initWS() {
      if (ws && (ws.readyState === WebSocket.OPEN || ws.readyState === WebSocket.CONNECTING)) return;
      ws = new WebSocket("wss://api.elevenlabs.io/v1/convai/conversation?agent_id=" + EL_AGENT);
      ws.onopen  = function() {
        console.log("EL WS open");
        // Required: without this first message the agent never starts talking.
        ws.send(JSON.stringify({type:"conversation_initiation_client_data"}));
        // Keep the session alive while the user is typing.
        keepAlive = setInterval(function(){
          if (ws && ws.readyState === WebSocket.OPEN) ws.send(JSON.stringify({type:"user_activity"}));
        }, 20000);
      };
      ws.onerror = function() { stopWS(); };
      ws.onclose = function() { stopWS(); };
      ws.onmessage = function(evt) {
        try {
          var msg = JSON.parse(evt.data);
          if (msg.type === "agent_response") {
            var txt = (msg.agent_response_event || {}).agent_response || "";
            // Strip voice-only expressive tags like [happy] or [warm] from the text bubble.
            txt = txt.replace(/\\[[a-z ]+\\]\\s*/gi, "").trim();
            if (txt) { removeTyping(); appendBubble("maya", txt); talkFor(txt); }
          } else if (msg.type === "ping") {
            var eid = (msg.ping_event || {}).event_id || 0;
            ws.send(JSON.stringify({type:"pong",event_id:eid}));
          }
        } catch(e) {}
      };
    }

    function appendBubble(who, text) {
      var area = document.getElementById("chat-messages");
      var wrap = document.createElement("div");
      wrap.className = "chat-bubble " + (who === "maya" ? "maya-bubble" : "user-bubble");
      var av = document.createElement("div");
      av.className = who === "maya" ? "bub-avatar" : "user-avatar";
      av.textContent = who === "maya" ? "M" : "U";
      var bub = document.createElement("div");
      bub.className = "bub-text";
      bub.textContent = text;
      wrap.appendChild(av); wrap.appendChild(bub);
      area.appendChild(wrap);
      area.scrollTop = area.scrollHeight;
    }

    function showTyping() {
      if (document.getElementById("typing-indicator")) return;
      var area = document.getElementById("chat-messages");
      var wrap = document.createElement("div");
      wrap.className = "chat-bubble maya-bubble";
      wrap.id = "typing-indicator";
      var av = document.createElement("div"); av.className = "bub-avatar"; av.textContent = "M";
      var bub = document.createElement("div"); bub.className = "bub-text";
      bub.innerHTML = '<span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span>';
      wrap.appendChild(av); wrap.appendChild(bub);
      area.appendChild(wrap);
      area.scrollTop = area.scrollHeight;
    }

    function removeTyping() {
      var el = document.getElementById("typing-indicator");
      if (el) el.remove();
    }

    function sendMsg() {
      var input = document.getElementById("chat-input");
      var text  = (input.value || "").trim();
      if (!text) return;
      input.value = "";
      appendBubble("user", text);
      showTyping();
      if (!ws || ws.readyState !== WebSocket.OPEN) {
        initWS();
        setTimeout(function(){ doSend(text); }, 900);
      } else {
        doSend(text);
      }
    }

    function doSend(text) {
      if (ws && ws.readyState === WebSocket.OPEN) {
        ws.send(JSON.stringify({type:"user_message",text:text}));
      } else {
        removeTyping();
        appendBubble("maya", "I'm having trouble connecting. Please try the Talk to Maya option or refresh the page.");
      }
    }
    </script>
    """

    # Live avatar + voice call (plain strings, so no f-string brace escaping)
    _avatar_css = """
    <style>
      .avatar {
        width: 190px; height: 190px; border-radius: 50%; overflow: hidden;
        position: relative; margin-bottom: 10px;
        background: radial-gradient(circle at 50% 40%, #fff 0%, #f7e6ef 100%);
        box-shadow: 0 0 0 4px #f3dbe8;
        transition: box-shadow .25s;
      }
      .avatar.live     { box-shadow: 0 0 0 4px #8D0E57; }
      .avatar.speaking { animation: ring 1.4s ease-out infinite; }
      @keyframes ring {
        0%   { box-shadow: 0 0 0 4px #8D0E57, 0 0 0 4px rgba(141,14,87,.45); }
        100% { box-shadow: 0 0 0 4px #8D0E57, 0 0 0 16px rgba(141,14,87,0); }
      }
      /* The image is 661x901; everything inside is placed in % of that, so it scales together. */
      .avatar-inner {
        position: absolute; width: 280px; height: 382px; left: -47px; top: -46px;
        animation: breathe 5s ease-in-out infinite; transform-origin: 50% 60%;
      }
      @keyframes breathe {
        0%,100% { transform: translateY(0) rotate(0deg); }
        50%     { transform: translateY(-2px) rotate(.6deg); }
      }
      .avatar-inner img { width: 100%; height: 100%; display: block; }
      .avatar3d { position: absolute; inset: 0; opacity: 0; transition: opacity .6s; }
      .avatar.has3d .avatar3d { opacity: 1; }
      /* 3D mode: a dark stage showing head and shoulders (like the HeadAudio demo) */
      .avatar.stage3d {
        width: 100%; max-width: 400px; height: 330px; border-radius: 22px;
        background: radial-gradient(ellipse at 50% 35%, #2e2e2e 0%, #202020 60%, #161616 100%);
        box-shadow: 0 10px 30px rgba(0,0,0,.25);
      }
      .avatar.stage3d.live     { box-shadow: 0 0 0 3px #8D0E57, 0 10px 30px rgba(0,0,0,.25); }
      .avatar.stage3d.speaking { animation: none; box-shadow: 0 0 0 3px #d0408c, 0 10px 30px rgba(0,0,0,.25); }
      .avatar.has3d .avatar-inner { visibility: hidden; }
      .lid {
        position: absolute; top: 28.6%; width: 14%; height: 7.2%;
        border-radius: 50% 50% 50% 50% / 60% 60% 40% 40%;
        background: linear-gradient(180deg, #dca074 0%, #d0905f 65%, #b97348 100%);
        border-bottom: 3px solid #2a160c;
        box-shadow: inset 0 -3px 4px rgba(90,40,15,.35);
        transform: scaleY(0); transform-origin: 50% 0%;
        transition: transform 70ms ease-in;
      }
      .lid-l { left: 31.9%; }
      .lid-r { left: 55.8%; }
      .avatar.blink .lid { transform: scaleY(1); }
      .mouth {
        position: absolute; left: 45.6%; width: 9.6%; top: 44.8%; height: 3.4%;
        border-radius: 45% 45% 50% 50% / 35% 35% 65% 65%;
        background: radial-gradient(ellipse at 50% 70%, #6e1f1f 0%, #3a0b0b 80%);
        border: 2px solid #b8573f; border-top-width: 1.5px;
        overflow: hidden; opacity: 0;
        transform: translateY(-50%) scaleY(0.1); transform-origin: 50% 30%;
      }
      .mouth::before {  /* upper teeth */
        content: ""; position: absolute; left: 14%; right: 14%; top: 0; height: 26%;
        background: #f6efe9; border-radius: 0 0 40% 40%;
      }
      .call-btn {
        padding: 12px 26px; border-radius: 999px; border: none; cursor: pointer;
        background: #8D0E57; color: #fff; font: 600 14px 'Inter', sans-serif;
        box-shadow: 0 6px 18px rgba(141,14,87,.3); transition: background .2s, transform .1s;
      }
      .call-btn:hover  { background: #a01468; }
      .call-btn:active { transform: scale(.97); }
      .call-btn.end    { background: #444; }
      .call-btn:disabled { opacity: .6; cursor: default; }
    </style>
    """

    _avatar_js = """
    <script>
    /* ---------- Live avatar ---------- */
    var avatarEl = document.getElementById("avatar");
    var mouthEl  = document.getElementById("mouth");
    var conv = null;          // ElevenLabs voice session
    var agentMode = "listening";
    var callLive = false;     // true between onConnect and onDisconnect
    var talkUntil = 0;        // chat mode: move the mouth for a while after a reply
    var mouthLevel = 0;

    // Blink every 2.5-6 s, sometimes twice.
    function blinkOnce() {
      avatarEl.classList.add("blink");
      setTimeout(function(){ avatarEl.classList.remove("blink"); }, 130);
    }
    (function blinkLoop() {
      blinkOnce();
      if (Math.random() < 0.2) setTimeout(blinkOnce, 260);
      setTimeout(blinkLoop, 2500 + Math.random() * 3500);
    })();

    function talkFor(text) {
      if (conv) return;  // voice call drives the mouth from real audio
      talkUntil = Date.now() + Math.min(9000, 600 + text.length * 55);
    }

    function speechLevel() {
      if (conv) {
        var v = 0;
        try { v = conv.getOutputVolume(); } catch (e) {}
        return (typeof v === "number") ? v : 0;
      }
      if (Date.now() < talkUntil) {
        // Fake syllables for text replies: a mix of two rhythms.
        var t = Date.now();
        return Math.max(0, 0.45 * Math.sin(t / 85) + 0.3 * Math.sin(t / 37) + 0.25);
      }
      return 0;
    }

    /* 3D head: pick mouth shapes (visemes) from the voice's frequency bands.
       Works for any language because it listens to the sound, not the words. */
    var VISEMES = ["viseme_aa", "viseme_O", "viseme_E", "viseme_SS", "viseme_PP"];
    var visemeVals = {};
    function bandAvg(data, f0, f1, nyquist) {
      var n = data.length, a = Math.floor(f0 / nyquist * n), b = Math.min(n, Math.ceil(f1 / nyquist * n)), s = 0;
      for (var i = a; i < b; i++) s += data[i];
      return b > a ? s / (b - a) / 255 : 0;
    }
    function visemeTargets(level) {
      var t = {}; VISEMES.forEach(function (v) { t[v] = 0; });
      var open = Math.max(0, Math.min(1, (level - 0.04) * 2.2));
      if (open <= 0) { t.viseme_PP = mouthLevel > 0.05 ? 0.25 : 0; return t; }
      var data = null;
      if (conv && conv.getOutputByteFrequencyData) { try { data = conv.getOutputByteFrequencyData(); } catch (e) {} }
      if (data && data.length) {
        var ny = 8000;  // websocket audio is 16 kHz
        var lo = bandAvg(data, 150, 600, ny), mid = bandAvg(data, 600, 1500, ny),
            hi = bandAvg(data, 1500, 3500, ny), air = bandAvg(data, 3500, 7500, ny);
        var tot = lo + mid + hi + 1e-3;
        t.viseme_aa = open * Math.min(1, 2.8 * mid / tot);
        t.viseme_O  = open * Math.min(1, 2.0 * lo / tot);
        t.viseme_E  = open * Math.min(1, 2.6 * hi / tot);
        t.viseme_SS = Math.max(0, Math.min(1, 2 * air - mid)) * 0.6;
      } else {
        // chat replies: cycle through shapes
        var k = Math.floor(Date.now() / 140) % 3;
        t[["viseme_aa", "viseme_O", "viseme_E"][k]] = open;
      }
      VISEMES.forEach(function (v) { t[v] = Math.min(0.7, t[v]); });
      return t;
    }

    // Mouth follows the agent's output volume (0..1), smoothed.
    (function mouthLoop() {
      var target = speechLevel();
      mouthLevel += (target - mouthLevel) * (target > mouthLevel ? 0.5 : 0.25);
      var open = mouthLevel < 0.06 ? 0 : Math.min(1, 0.25 + mouthLevel * 1.2);
      mouthEl.style.opacity = open > 0 ? 1 : 0;
      mouthEl.style.transform = "translateY(-50%) scaleY(" + Math.max(0.1, open) + ")";
      if (window.maya3d && !(conv && window.headAudioActive)) {
        var tv = visemeTargets(mouthLevel);
        VISEMES.forEach(function (v) {
          if (Math.abs((visemeVals[v] || 0) - tv[v]) > 0.02) { window.maya3d.setValue(v, tv[v], 60); visemeVals[v] = tv[v]; }
        });
      }
      requestAnimationFrame(mouthLoop);
    })();

    /* ---------- Voice call (ElevenLabs JS SDK) ---------- */
    var callBtn  = document.getElementById("call-btn");
    var statusEl = document.getElementById("voice-status");
    var IDLE_HINT = statusEl.textContent;

    function setCallUI(state) {
      avatarEl.classList.toggle("live", state === "listening" || state === "speaking");
      avatarEl.classList.toggle("speaking", state === "speaking");
      callBtn.disabled = state === "connecting";
      callBtn.classList.toggle("end", state === "listening" || state === "speaking");
      callBtn.innerHTML = (state === "idle") ? "&#127897;&#xFE0F; Start talking"
                        : (state === "connecting") ? "Connecting&#x2026;" : "End call";
      statusEl.textContent = { idle: IDLE_HINT, connecting: "Connecting to Maya\u2026",
        listening: "Maya is listening\u2026", speaking: "Maya is speaking\u2026" }[state] || IDLE_HINT;
    }

    // If the SDK didn't load, fall back to the standard ElevenLabs widget orb.
    function useWidgetFallback() {
      var wrap = document.getElementById("voice-wrap");
      wrap.innerHTML = '<elevenlabs-convai agent-id="' + EL_AGENT + '"></elevenlabs-convai>';
      var s = document.createElement("script");
      s.src = "https://unpkg.com/@elevenlabs/convai-widget-embed"; s.async = true;
      document.body.appendChild(s);
      statusEl.textContent = "Tap the orb to talk to Maya";
    }
    if (!window.ElevenLabsClient) useWidgetFallback();

    async function toggleCall() {
      if (conv) { var c = conv; conv = null; callLive = false; setCallUI("idle"); try { await c.endSession(); } catch (e) {} return; }
      setCallUI("connecting");
      agentMode = "listening";
      try {
        await navigator.mediaDevices.getUserMedia({ audio: true });
      } catch (e) {
        setCallUI("idle");
        statusEl.textContent = "Please allow microphone access to talk to Maya.";
        return;
      }
      try {
        conv = await ElevenLabsClient.Conversation.startSession({
          agentId: EL_AGENT,
          connectionType: "websocket",
          onConnect: function () { callLive = true; setCallUI(agentMode); },
          onDisconnect: function (d) { callLive = false; console.log("Maya call ended", JSON.stringify(d)); conv = null; setCallUI("idle"); },
          onError: function (m) { console.warn("Maya voice error", m); },
          onModeChange: function (p) {
        agentMode = p.mode === "speaking" ? "speaking" : "listening";
        if (callLive) setCallUI(agentMode);
      }
        });
        if (window.attachLipSync) window.attachLipSync(conv);
      } catch (e) {
        console.warn("Maya voice failed", e);
        conv = null; setCallUI("idle");
        statusEl.textContent = "Couldn't connect to Maya. Please try again.";
      }
    }
    </script>
    """

    html = html.replace("</head>", _avatar_css + "</head>", 1)
    if avatar_3d:
        html = html.replace("</head>", _AVATAR_3D_HEAD + "</head>", 1)
        _js = _js + _AVATAR_3D_JS.replace("__GLB_PATH__", avatar_3d)
    _js = _js + _avatar_js

    # Inject JS before </body>, using the same agent id as the voice widget
    html = html.replace("</body>", _js.replace("__AGENT_ID__", agent_id) + "</body>", 1)

    components.html(html, height=960 if avatar_3d else 820, scrolling=False)


# 3D talking head (TalkingHead, MIT: github.com/met4citizen/TalkingHead) on three.js.
_AVATAR_3D_HEAD = """
<script type="importmap">
{ "imports": {
    "three": "https://cdn.jsdelivr.net/npm/three@0.186.0/build/three.module.js",
    "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.186.0/examples/jsm/",
    "talkinghead": "https://cdn.jsdelivr.net/npm/@met4citizen/talkinghead@1.8.2/modules/talkinghead.mjs",
    "headaudio": "https://cdn.jsdelivr.net/npm/@met4citizen/headaudio@1.1.0/dist/headaudio.min.mjs"
} }
</script>
"""

_AVATAR_3D_JS = """
<script type="module">
import { TalkingHead } from "talkinghead";
import { HeadAudio } from "headaudio";
const HA_BASE = "https://cdn.jsdelivr.net/npm/@met4citizen/headaudio@1.1.0/dist/";
const box = document.getElementById("avatar3d");
const stage = document.getElementById("avatar");
stage.classList.add("stage3d");
try {
  const head = new TalkingHead(box, {
    cameraView: "upper", cameraDistance: -0.6, cameraRotateEnable: false, lipsyncModules: [],
    modelPixelRatio: Math.min(2, window.devicePixelRatio || 1), modelFPS: 30,
    // Same look as the HeadAudio demo: environment light only.
    lightAmbientIntensity: 0, lightDirectIntensity: 0, lightSpotIntensity: 0,
    avatarIdleEyeContact: 0.85, avatarSpeakingEyeContact: 0.8
  });
  await head.showAvatar({
    url: new URL("__GLB_PATH__", document.baseURI).href,
    body: "F", avatarMood: "neutral"
  });
  window.maya3d = head;
  document.getElementById("avatar").classList.add("has3d");

  // HeadAudio (MIT): listens to Maya's voice and picks the mouth shape for each sound.
  let lipsync = null;
  head.opt.update = (dt) => { if (lipsync) lipsync.update(dt); };
  window.attachLipSync = async (conv) => {
    window.headAudioActive = false;
    lipsync = null;
    try {
      const analyser = conv.output && conv.output.getAnalyser && conv.output.getAnalyser();
      if (!analyser) return;
      const ctx = analyser.context;
      const src = await (await fetch(HA_BASE + "headworklet.min.mjs")).text();
      const blobUrl = URL.createObjectURL(new Blob([src], { type: "text/javascript" }));
      await ctx.audioWorklet.addModule(blobUrl);
      const node = new HeadAudio(ctx, {
        visemeMinMs: 90,
        parameterData: { vadGateActiveDb: -45, vadGateInactiveDb: -60, silMode: 0 }
      });
      await node.loadModel(HA_BASE + "model-en-mixed.bin");
      node.onvalue = (key, value) => {
        if (head.mtAvatar[key]) Object.assign(head.mtAvatar[key], { newvalue: value, needsUpdate: true });
      };
      let lastEnded = 0;
      node.onended = () => { lastEnded = Date.now(); };
      node.onstarted = () => {
        if (Date.now() - lastEnded > 400) { head.lookAtCamera(500); if (Math.random() < 0.5) head.speakWithHands(); }
      };
      analyser.connect(node);
      lipsync = node;
      window.headAudioActive = true;
    } catch (e) {
      console.warn("HeadAudio lip-sync unavailable, using simple mouth movement", e);
    }
  };
} catch (e) {
  console.warn("3D Maya unavailable, keeping the photo", e);
  stage.classList.remove("stage3d");
  box.remove();
}
</script>
"""
