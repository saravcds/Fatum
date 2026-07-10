import streamlit as st

st.set_page_config(
    page_title="Guardian Group — Under Development",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      html, body, [class*="css"] { margin: 0; padding: 0; }
      .stApp {
        background: linear-gradient(160deg, #5a0035 0%, #8D0E57 55%, #b01268 100%);
        min-height: 100vh;
      }
      #MainMenu, footer, header { visibility: hidden; }
      .block-container {
        padding: 0 !important;
        max-width: 520px !important;
        margin: 0 auto;
      }
      .card {
        background: white;
        border-radius: 28px;
        overflow: hidden;
        box-shadow: 0 30px 80px rgba(0, 0, 0, 0.28);
        margin: 24px 10px 24px;
      }
      .header {
        background: #8D0E57;
        padding: 18px 24px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        color: white;
      }
      .brand {
        font-size: 18px;
        font-weight: 700;
        letter-spacing: 0.04em;
      }
      .pill {
        background: rgba(255,255,255,0.16);
        border: 1px solid rgba(255,255,255,0.25);
        border-radius: 999px;
        padding: 6px 10px;
        font-size: 11px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
      }
      .hero {
        padding: 28px 24px 22px;
        text-align: center;
        background: linear-gradient(180deg, #fdf8fb 0%, #ffffff 100%);
      }
      .hero h1 {
        margin: 0 0 12px;
        font-size: 28px;
        line-height: 1.2;
        color: #1f1f1f;
      }
      .hero p {
        margin: 0 auto 18px;
        font-size: 15px;
        line-height: 1.6;
        color: #5c5c5c;
        max-width: 420px;
      }
      .list {
        display: grid;
        gap: 10px;
        margin-top: 16px;
      }
      .item {
        background: #faf2f8;
        border: 1px solid #f0dcea;
        border-radius: 14px;
        padding: 10px 12px;
        color: #8D0E57;
        font-weight: 600;
        font-size: 14px;
      }
      .footer {
        background: #f7f7f7;
        border-top: 1px solid #f0dcea;
        padding: 16px 20px;
        text-align: center;
        color: #777;
        font-size: 13px;
      }
    </style>
    <div class="card">
      <div class="header">
        <div class="brand">Guardian Group</div>
        <div class="pill">Under Development</div>
      </div>
      <div class="hero">
        <h1>A new version is on its way with exciting features.</h1>
        <p>We are shaping something special for you with a smoother experience, smarter support, and fresh ways to help you move forward.</p>
        <div class="list">
          <div class="item">✨ Smarter conversations</div>
          <div class="item">⚡ Faster responses</div>
          <div class="item">🛡️ A more helpful experience</div>
        </div>
      </div>
      <div class="footer">Stay tuned — something great is coming soon.</div>
    </div>
    """,
    unsafe_allow_html=True,
)
