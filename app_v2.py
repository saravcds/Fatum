import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Guardian Group — Maya AI Advisor (v2)",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Maya v2: runs on the ElevenLabs test agent "Maya TEST - Papiamento".
# The live POC (app.py) stays on agent_1601kvbas7m8f7wrsn0q4tfp4tjb.
# To point this page at another agent without a code change, set MAYA_AGENT_ID in Streamlit secrets.
DEFAULT_AGENT_ID = "agent_4801m9ydec13eht82r530hpa2pdr"
try:
    AGENT_ID = st.secrets.get("MAYA_AGENT_ID", DEFAULT_AGENT_ID)
except Exception:  # no secrets.toml when running locally
    AGENT_ID = DEFAULT_AGENT_ID

_IMG_PATH = Path(__file__).parent / "assets" / "maya.png"
MAYA_IMG = base64.b64encode(_IMG_PATH.read_bytes()).decode("ascii")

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
      <span class="lp">🇨🇼 PAP</span>
      <span class="lp">🇳🇱 NL</span>
      <span class="lp">🇬🇧 EN</span>
    </div>
  </div>

  <!-- Maya -->
  <div class="maya-section">

    <!-- Maya photo with transparent background -->
    <div class="maya-photo-wrap">
      <img src="data:image/png;base64,{MAYA_IMG}" alt="Maya" />
    </div>

    <div class="maya-name">Maya</div>
    <div class="maya-sub">AI Insurance Advisor &middot; Guardian Group &middot; v2</div>

  </div>

  <!-- Tab Bar -->
  <div class="tab-bar">
    <button class="tab-btn active" id="tab-voice" onclick="switchTab('voice')">&#127897;&#xFE0F; Talk to Maya</button>
    <button class="tab-btn" id="tab-chat" onclick="switchTab('chat')">&#128172; Start Chat</button>
  </div>

  <!-- Voice Panel -->
  <div id="panel-voice" class="panel">
    <div class="widget-wrap" style="padding:22px 24px 18px;">
      <elevenlabs-convai agent-id="{AGENT_ID}"></elevenlabs-convai>
    </div>
    <p class="panel-hint">Tap the orb to talk to Maya in Papiamentu, Dutch or English</p>
  </div>

  <!-- Chat Panel -->
  <div id="panel-chat" class="panel" style="display:none;">
    <div class="chat-area" id="chat-messages">
    </div>
    <div class="chat-footer">
      <div class="chat-input-row">
        <input type="text" id="chat-input" class="chat-input"
          placeholder="Skirbi, typ of type a message&#x2026;"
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

<script src="https://unpkg.com/@elevenlabs/convai-widget-embed" async type="text/javascript"></script>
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
        txt = txt.replace(/\[[a-z ]+\]\s*/gi, "").trim();
        if (txt) { removeTyping(); appendBubble("maya", txt); }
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

# Inject JS before </body>, using the same agent id as the voice widget
html = html.replace("</body>", _js.replace("__AGENT_ID__", AGENT_ID) + "</body>", 1)

components.html(html, height=820, scrolling=False)
