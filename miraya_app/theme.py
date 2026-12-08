"""90's look: Windows-95 style windows on a teal desktop, pixel fonts, marquee and blinking tags."""

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap');

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
  background-color: #008080 !important;
  background-image: radial-gradient(#0a9a9a 1px, transparent 1px) !important;
  background-size: 6px 6px !important;
}
[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { background: #C0C0C0 !important; border-right: 3px outset #fff; }
[data-testid="stSidebar"] * { color: #000 !important; }

.block-container { max-width: 1100px; }

h1, h2, h3, h4 { font-family: 'Press Start 2P', monospace !important; color: #000; line-height: 1.5 !important; }
p, li, label, span, div, input, textarea { font-family: 'VT323', 'Courier New', monospace; font-size: 1.15rem; }
p, li { line-height: 1.25 !important; }
[class*="st-key-win"] { padding: 14px !important; }
code, pre { font-family: 'Courier New', monospace !important; font-size: 0.85rem !important; }

/* Streamlit containers with border -> Win95 windows */
[data-testid="stVerticalBlockBorderWrapper"], [class*="st-key-win"] {
  background: #C0C0C0 !important;
  border: 3px outset #ffffff !important;
  border-radius: 0 !important;
  box-shadow: 4px 4px 0 #000;
}

/* Buttons */
.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {
  background: #C0C0C0 !important; color: #000 !important;
  border: 3px outset #ffffff !important; border-radius: 0 !important;
  font-family: 'Press Start 2P', monospace !important; font-size: 0.65rem !important;
  padding: 0.6rem 1rem !important; box-shadow: 2px 2px 0 #000;
}
.stButton > button:active, [data-testid="stFormSubmitButton"] > button:active { border-style: inset !important; }
.stButton > button[kind^="primary"], [data-testid="stFormSubmitButton"] > button[kind^="primary"] {
  background: #000080 !important; color: #fff !important;
}

/* Inputs */
input, textarea, [data-baseweb="select"] > div {
  background: #fff !important; border-radius: 0 !important; border: 2px inset #808080 !important;
}

.win { background:#C0C0C0; border:3px outset #fff; box-shadow:4px 4px 0 #000; margin: 0 0 18px 0; }
.win-title {
  background: linear-gradient(90deg, #000080, #1084d0); color:#fff;
  font-family:'Press Start 2P', monospace; font-size:0.7rem; padding:6px 8px;
  display:flex; justify-content:space-between; align-items:center;
}
.win-title .btns span {
  display:inline-block; width:16px; height:14px; margin-left:3px; background:#C0C0C0;
  border:2px outset #fff; color:#000; font-size:0.55rem; text-align:center; line-height:10px;
}
.win-body { padding: 14px 16px; color:#000; font-family:'VT323', monospace; font-size:1.25rem; }

.hero {
  text-align:center; color:#ffff00; font-family:'Press Start 2P', monospace;
  font-size: 2.1rem; text-shadow: 4px 4px 0 #ff00ff, 8px 8px 0 #000; margin: 10px 0 4px 0;
}
.sub { text-align:center; color:#fff; font-family:'VT323', monospace; font-size:1.6rem; text-shadow: 2px 2px 0 #000; }
marquee { background:#000; color:#00ff00; font-family:'VT323', monospace; font-size:1.4rem; padding:4px 0; border:2px inset #808080; }

@keyframes blink { 50% { opacity: 0; } }
.blink { animation: blink 1s steps(1) infinite; color:#ff0000; font-family:'Press Start 2P', monospace; font-size:0.6rem; }
.new { background:#ff0000; color:#ffff00; font-family:'Press Start 2P', monospace; font-size:0.55rem; padding:2px 5px; margin-left:6px; animation: blink 1s steps(1) infinite; }

.step { display:flex; gap:14px; align-items:flex-start; background:#fff; border:2px inset #808080; padding:10px 12px; }
.step .num {
  min-width:46px; height:46px; background:#000080; color:#ffff00; font-family:'Press Start 2P', monospace;
  display:flex; align-items:center; justify-content:center; border:3px outset #4040ff; font-size:0.9rem;
}
.step .txt .ttl, .step .txt .ttl * { font-family:'Press Start 2P', monospace; font-size:0.7rem !important; display:block; margin-bottom:6px; color:#000080; font-family:"Press Start 2P", monospace !important; }
.arrow { text-align:center; color:#000; font-family:'Press Start 2P', monospace; font-size:0.9rem; margin:4px 0; }
.who { display:inline-block; font-family:'Press Start 2P', monospace; font-size:0.5rem; padding:3px 6px; margin-top:6px; border:2px outset #fff; }
.who.you { background:#ffff00; } .who.claude { background:#ff99cc; } .who.hf { background:#99ffcc; }

.bar { display:flex; gap:3px; border:2px inset #808080; background:#fff; padding:3px; margin-top:8px; }
.bar div { flex:1; height:16px; background:#000080; }
.bar div.off { background:#fff; }

.footer { text-align:center; color:#fff; font-family:'VT323', monospace; font-size:1.2rem; text-shadow:1px 1px 0 #000; margin-top:24px; }
.badge { display:inline-block; background:#000; color:#00ff00; border:2px outset #808080; padding:2px 8px; margin:0 4px; font-family:'VT323', monospace; }
hr { border-top: 2px groove #fff !important; }
</style>
"""


def apply():
    st.markdown(CSS, unsafe_allow_html=True)


def window(title: str, body_html: str):
    st.markdown(
        f"""<div class="win"><div class="win-title"><span>{title}</span>
        <span class="btns"><span>_</span><span>□</span><span>×</span></span></div>
        <div class="win-body">{body_html}</div></div>""",
        unsafe_allow_html=True,
    )


def title_bar(title: str):
    st.markdown(
        f"""<div class="win" style="margin-bottom:0"><div class="win-title"><span>{title}</span>
        <span class="btns"><span>_</span><span>□</span><span>×</span></span></div></div>""",
        unsafe_allow_html=True,
    )


def progress(done: int, total: int):
    cells = "".join("<div></div>" if i < done else '<div class="off"></div>' for i in range(total))
    st.markdown(f'<div class="bar">{cells}</div>', unsafe_allow_html=True)
