import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="NEON RUSH 3D | Car Racing",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

ROOT = Path(__file__).parent
GAME_FILE = ROOT / "game.html"

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Inter:wght@400;600;800&display=swap');
    .stApp { background: radial-gradient(circle at 50% 0%, #142b45 0%, #080d18 52%, #05070d 100%); color: #f5f7fb; }
    header, footer, #MainMenu {visibility:hidden;}
    .block-container {padding-top: 1.2rem; padding-bottom: 0.5rem; max-width: 1500px;}
    .hero {text-align:center; padding: 4px 0 12px;}
    .hero h1 {font-family:Orbitron, sans-serif; font-weight:900; letter-spacing:3px; font-size:clamp(28px,4vw,48px); margin:0; color:#f8fbff;}
    .hero h1 span {color:#ffb21c; text-shadow:0 0 18px #ff8c1a;}
    .hero p {color:#a9bbd0; margin:5px 0 0; letter-spacing:2px; font-size:12px; text-transform:uppercase;}
    .hint {text-align:center;color:#a9bbd0;font-size:12px;margin:6px 0 0;}
</style>
<div class="hero">
  <h1>NEON <span>RUSH</span> 3D</h1>
  <p>Night Drive • Dodge Traffic • Beat Your Best</p>
</div>
""", unsafe_allow_html=True)

if not GAME_FILE.exists():
    st.error("game.html is missing. Keep it in the same folder as app.py.")
else:
    html = GAME_FILE.read_text(encoding="utf-8")
    components.html(html, height=760, scrolling=False)

st.markdown('<div class="hint">Keyboard: ← → or A / D to steer • ↑ / W to accelerate • ↓ / S to brake • Space for nitro • Mobile: use the on-screen controls</div>', unsafe_allow_html=True)
