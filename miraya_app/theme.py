"""Modern look: lime-yellow canvas, white rounded cards, bold type, hover and entrance animations."""

import streamlit as st

LIME = "#E4FF4F"
INK = "#0F1115"

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {{
  background: radial-gradient(1200px 600px at 85% -10%, #F4FFB0 0%, transparent 60%), {LIME} !important;
}}
[data-testid="stHeader"] {{ background: transparent !important; }}
[data-testid="stSidebar"] {{ background: {INK} !important; }}
[data-testid="stSidebar"] * {{ color: #F5F7EE !important; }}
[data-testid="stSidebar"] [role="radiogroup"] label {{ padding: 8px 12px; border-radius: 12px; transition: background .2s; }}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {{ background: rgba(228,255,79,.15); }}
[data-testid="stSidebar"] .stButton > button {{ background: transparent !important; border-color: #F5F7EE !important; }}

.block-container {{ max-width: 1680px !important; padding: 2rem 3rem 4rem !important; }}

html, body, p, li, label, input, textarea, button, .card details div, .chip, .stat span, .sub {{ font-family: 'Inter', sans-serif !important; }}
h1, h2, h3, h4 {{ font-family: 'Space Grotesk', sans-serif !important; letter-spacing: -0.02em; }}

/* cards */
[class*="st-key-win"] {{
  background: #FFFFFF !important; border-radius: 24px !important; padding: 26px !important;
  box-shadow: 0 1px 0 rgba(15,17,21,.06), 0 24px 48px -28px rgba(15,17,21,.45) !important;
  border: 1px solid rgba(15,17,21,.06) !important; animation: rise .5s ease both;
}}
[data-testid="stVerticalBlockBorderWrapper"] {{ border-radius: 24px !important; }}
@keyframes rise {{ from {{ opacity:0; transform: translateY(14px); }} to {{ opacity:1; transform:none; }} }}

/* buttons */
.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {{
  border-radius: 999px !important; border: 1.5px solid {INK} !important; background: #fff !important;
  color: {INK} !important; font-weight: 600 !important; padding: .55rem 1.3rem !important;
  transition: transform .15s ease, box-shadow .15s ease;
}}
.stButton > button:hover, .stDownloadButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {{
  transform: translateY(-2px); box-shadow: 0 10px 20px -10px rgba(15,17,21,.55);
}}
.stButton > button[kind^="primary"], [data-testid="stFormSubmitButton"] > button[kind^="primary"] {{
  background: {INK} !important; color: {LIME} !important;
}}
.stButton > button[kind^="primary"] *, [data-testid="stFormSubmitButton"] > button[kind^="primary"] * {{ color: {LIME} !important; }}
input, textarea, [data-baseweb="select"] > div {{ border-radius: 14px !important; }}

/* hero */
.hero-wrap {{ display:flex; align-items:flex-end; justify-content:space-between; gap:24px; flex-wrap:wrap; margin: 8px 0 32px; }}
.eyebrow {{ display:inline-flex; gap:8px; align-items:center; background:{INK}; color:{LIME}; border-radius:999px;
  padding:6px 14px; font-weight:600; font-size:.85rem; }}
.eyebrow .dot {{ width:8px; height:8px; border-radius:50%; background:{LIME}; animation: pulse 1.6s infinite; }}
@keyframes pulse {{ 0%,100% {{ opacity:1; transform:scale(1); }} 50% {{ opacity:.35; transform:scale(.6); }} }}
.hero {{ font-family:'Space Grotesk', sans-serif; font-weight:700; font-size: clamp(2.6rem, 5.4vw, 5.4rem);
  line-height: 1.04; letter-spacing:-0.045em; color:{INK}; margin: 16px 0 18px; }}
.hero em {{ font-style:normal; background:{INK}; color:{LIME}; padding: 0 .2em .06em; border-radius: 16px; display:inline-block; line-height:1.05; }}
.sub {{ font-size:1.15rem; max-width: 640px; color:#2A2E36; }}
.stats {{ display:flex; gap:12px; flex-wrap:wrap; }}
.stat {{ background: rgba(255,255,255,.65); backdrop-filter: blur(8px); border-radius:18px; padding:14px 20px;
  min-width:130px; transition: transform .2s; }}
.stat:hover {{ transform: translateY(-4px); }}
.stat b {{ font-family:'Space Grotesk'; font-size:1.7rem; display:block; color:{INK}; }}
.stat span {{ color:#3A3F48; font-size:.85rem; }}

/* flow */
.flow {{ display:grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap:16px; align-items:start; }}
.card {{ background:#fff; border-radius:22px; padding:20px; border:1px solid rgba(15,17,21,.07);
  transition: transform .22s ease, box-shadow .22s ease; animation: rise .5s ease both; }}
.card:hover {{ transform: translateY(-6px); box-shadow: 0 26px 40px -22px rgba(15,17,21,.5); }}
.card:hover .num {{ background:{LIME}; color:{INK}; transform: rotate(-8deg); }}
.card .num {{ width:44px; height:44px; border-radius:14px; background:{INK}; color:{LIME}; display:flex;
  align-items:center; justify-content:center; font-family:'Space Grotesk'; font-weight:700; transition: all .22s; }}
.card h4 {{ margin: 14px 0 6px; font-size:1.1rem; color:{INK}; }}
.card p {{ margin:0; font-size:.93rem; color:#3A3F48; line-height:1.45; }}
.card details {{ margin-top:10px; }}
.card details summary {{ cursor:pointer; list-style:none; font-weight:600; font-size:.85rem; color:{INK}; }}
.card details summary::-webkit-details-marker {{ display:none; }}
.card details summary::after {{ content:" +"; }}
.card details[open] summary::after {{ content:" −"; }}
.card details div {{ font-size:.88rem; color:#3A3F48; margin-top:6px; line-height:1.45; }}
.chip {{ display:inline-block; margin-top:12px; border-radius:999px; padding:4px 10px; font-size:.75rem; font-weight:600; color:{INK}; }}
.chip.you {{ background:#EEF0E6; }} .chip.claude {{ background:#FFE1CC; }} .chip.hf {{ background:#D6F0FF; }}

.section-title {{ font-family:'Space Grotesk'; font-weight:700; font-size:1.7rem; margin: 6px 0 14px; color:{INK};
  display:flex; gap:10px; align-items:center; letter-spacing:-0.02em; }}
.section-title .tag {{ font-size:.78rem; background:{INK}; color:{LIME}; padding:4px 10px; border-radius:999px; font-family:'Inter'; }}

.bar {{ height:10px; border-radius:999px; background: rgba(255,255,255,.18); overflow:hidden; margin-top:10px; }}
.bar div {{ height:100%; background:{LIME}; border-radius:999px; transition: width .6s ease; }}
.info-card {{ background:{INK}; border-radius:24px; padding:22px 24px; margin-top:16px; animation: rise .6s ease both; }}
.info-card, .info-card p, .info-card div {{ color:#D9DCCF; font-size:.95rem; line-height:1.5; }}
.info-card b {{ color:{LIME}; }}
.footer {{ text-align:center; margin-top:40px; color:#3A3F48; font-size:.9rem; }}
</style>
"""


def apply():
    st.markdown(CSS, unsafe_allow_html=True)


def title_bar(title: str, tag: str = ""):
    t = f'<span class="tag">{tag}</span>' if tag else ""
    st.markdown(f'<div class="section-title">{title}{t}</div>', unsafe_allow_html=True)


def window(title: str, body_html: str):
    st.markdown(f'<div class="info-card"><b>{title}</b><br><br>{body_html}</div>', unsafe_allow_html=True)


def progress(done: int, total: int):
    pct = round(100 * done / total)
    st.markdown(f'<div class="bar"><div style="width:{pct}%"></div></div>', unsafe_allow_html=True)
    st.caption(f"{done} of {total} steps done")
