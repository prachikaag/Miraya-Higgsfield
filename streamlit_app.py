"""Miraya x Higgsfield Content Studio - Streamlit app.

Every visitor signs in with their OWN Claude (Anthropic API) key and Higgsfield API key, so every prompt and every
generation is paid from their own accounts. Keys stay in the browser session only.
Run locally:  streamlit run streamlit_app.py
"""

import copy
import json
from datetime import date

import streamlit as st

from miraya_app import studio, theme
from miraya_app.clients import CLAUDE_MODELS, Claude, Higgsfield, HiggsfieldError, extract_json

st.set_page_config(page_title="Miraya x Higgsfield Studio", page_icon="🦚", layout="wide")
theme.apply()

ss = st.session_state
ss.setdefault("claude_key", None)
ss.setdefault("hf_key", None)
ss.setdefault("claude_model", list(CLAUDE_MODELS.values())[0])
ss.setdefault("jobs", copy.deepcopy(studio.DEFAULT_JOBS))
ss.setdefault("shoot", {})
ss.setdefault("ref_urls", {})
ss.setdefault("refs_field", studio.REFS_FIELD)

FLOW = [
    ("SIGN IN", "Log in with your own Claude API key and Higgsfield API key. All prompts and renders use YOUR credits.", "you"),
    ("PICK THE LOOK", "Choose a model, an outfit and a location from References, or upload your own photos. The outfit is never invented.", "you"),
    ("CHARACTER SHEET", "Claude studies the photos and writes the prompt. Higgsfield (Seedream) renders one 16:9, 3-panel sheet on soft grey. You approve or fix it.", "claude"),
    ("IMAGE DRAFTS", "Claude plans the 4:5 shot list. Higgsfield renders cheap 1k drafts, one output each. You tick the ones you like.", "hf"),
    ("FINALS + LOGO", "Picked drafts are re-rendered at the highest quality, then the gold Miraya logo is stamped bottom-centre at 1080x1350.", "hf"),
    ("REEL PROMPTS", "Claude writes Seedance 2.5 reel prompts (9:16). You paste them into Higgsfield and generate the reel there.", "claude"),
    ("CAPTION + SCORE", "Claude writes the reel and carousel captions with keywords. You score the shoot 1-5 so the next one is better.", "you"),
]
WHO = {"you": ("YOU", "you"), "claude": ("CLAUDE", "claude"), "hf": ("HIGGSFIELD", "hf")}


def signed_in() -> bool:
    return bool(ss.claude_key and ss.hf_key)


def claude() -> Claude:
    return Claude(ss.claude_key, ss.claude_model)


def hf() -> Higgsfield:
    return Higgsfield(*ss.hf_key)


# ------------------------------------------------------------------ landing
def landing():
    st.markdown('<div class="hero">MIRAYA x HIGGSFIELD</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub">~*~ the AI content studio for @miraya_india ~*~</div>', unsafe_allow_html=True)
    st.markdown(
        "<marquee scrollamount='6'>★ WELCOME TO THE STUDIO ★ character sheets ★ 4:5 carousels ★ 9:16 reels ★ "
        "captions ★ sign in with YOUR Claude + Higgsfield accounts ★ best viewed at 800x600 ★</marquee>",
        unsafe_allow_html=True,
    )
    st.write("")

    left, right = st.columns([3, 2], gap="large")
    with left:
        theme.title_bar("C:\\MIRAYA\\WHAT_TO_EXPECT.EXE")
        with st.container(border=True, key="win_1"):
            st.markdown('<span class="blink">► HOW A SHOOT WORKS ◄</span>', unsafe_allow_html=True)
            for i, (name, text, who) in enumerate(FLOW, 1):
                label, cls = WHO[who]
                st.markdown(
                    f'<div class="step"><div class="num">{i:02d}</div><div class="txt"><span class="ttl">{name}</span>{text}'
                    f'<br><span class="who {cls}">DONE BY: {label}</span></div></div>',
                    unsafe_allow_html=True,
                )
                if i < len(FLOW):
                    st.markdown('<div class="arrow">▼</div>', unsafe_allow_html=True)
            st.markdown("<br>Every step is a <b>gate</b>: nothing moves on until you say yes.", unsafe_allow_html=True)
            theme.progress(0, len(FLOW))

    with right:
        login_box()
        theme.window(
            "README.TXT",
            "<b>Why two logins?</b><br>Claude writes every prompt, plan and caption. Higgsfield renders every image. "
            "Both bill the account whose key you enter, never the site owner.<br><br>"
            "<b>Where are my keys kept?</b><br>Only in this browser session. They are not saved, logged or shared, "
            "and they are gone when you close the tab or press LOG OFF.<br><br>"
            "<b>Claude key:</b> console.anthropic.com → API Keys (uses API credits; a Claude.ai chat plan can't be used by other apps).<br>"
            "<b>Higgsfield key:</b> console.higgsfield.ai → API Keys (Key ID + Secret; uses your API balance).",
        )

    st.markdown(
        '<div class="footer">Made with ♥ in Siliguri &nbsp;<span class="badge">HTML 3.2</span>'
        '<span class="badge">NETSCAPE NOW!</span><span class="badge">Y2K READY</span></div>',
        unsafe_allow_html=True,
    )


def login_box():
    theme.title_bar("LOGIN.EXE <span class='new'>NEW!</span>")
    with st.container(border=True, key="win_2"):
        with st.form("login"):
            st.markdown("**1. CLAUDE** (Anthropic API)")
            ck = st.text_input("Claude API key", type="password", placeholder="sk-ant-...")
            model_label = st.selectbox("Claude model", list(CLAUDE_MODELS))
            st.markdown("**2. HIGGSFIELD** (API)")
            hk = st.text_input("Higgsfield Key ID", type="password")
            hs = st.text_input("Higgsfield Key Secret", type="password")
            go = st.form_submit_button("▶ LOG ON", type="primary", use_container_width=True)
        if go:
            if not (ck and hk and hs):
                st.error("Fill in all three fields.")
                return
            ok = True
            with st.spinner("Dialing up Claude..."):
                try:
                    Claude(ck, CLAUDE_MODELS[model_label]).validate()
                except Exception as e:  # noqa: BLE001
                    ok = False
                    st.error(f"Claude login failed: {type(e).__name__}. Check the key at console.anthropic.com.")
            with st.spinner("Dialing up Higgsfield..."):
                try:
                    Higgsfield(hk, hs).validate()
                except Exception as e:  # noqa: BLE001
                    ok = False
                    st.error(f"Higgsfield login failed: {e}")
            if ok:
                ss.claude_key, ss.hf_key, ss.claude_model = ck, (hk, hs), CLAUDE_MODELS[model_label]
                st.rerun()


# ------------------------------------------------------------------ studio helpers
def pick_images(kind: str, label: str, key: str) -> tuple[str, list[bytes], str]:
    """Returns (name, jpeg bytes list, notes) for a References folder or the visitor's own uploads."""
    options = studio.folders(kind) + ["＋ Upload my own"]
    choice = st.selectbox(label, options, key=f"{key}_sel")
    if choice == "＋ Upload my own":
        name = st.text_input(f"{label} name", key=f"{key}_name")
        files = st.file_uploader(f"{label} photos", type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=True, key=f"{key}_up")
        notes = st.text_area(f"{label} notes (optional)", key=f"{key}_notes", height=80)
        return name, [studio.to_jpeg(f.getvalue()) for f in files or []], notes
    paths = studio.folder_images(kind, choice)
    imgs = [studio.to_jpeg(p.read_bytes()) for p in paths]
    if imgs:
        st.image(imgs, width=110)
    else:
        st.caption("No photos in this folder yet.")
    return choice, imgs, studio.folder_notes(kind, choice)


def upload_refs(images: list[bytes]) -> list[str]:
    urls = []
    for img in images:
        h = hash(img)
        if h not in ss.ref_urls:
            ss.ref_urls[h] = hf().upload_image(img)
        urls.append(ss.ref_urls[h])
    return urls


def render(job_key: str, prompt: str, ref_images: list[bytes]) -> bytes:
    job = ss.jobs[job_key]
    box = st.empty()
    with st.spinner("Uploading references to Higgsfield..."):
        urls = upload_refs(ref_images[:10])
    body = {"prompt": prompt, **job["params"]}
    if urls:
        body[ss.refs_field] = urls
    res = hf().run(job["endpoint"], body, on_status=lambda s: box.info(f"Higgsfield: {s} ..."))
    box.empty()
    outs = Higgsfield.output_urls(res)
    if not outs:
        raise HiggsfieldError(f"Job finished without an image: {json.dumps(res)[:300]}")
    return studio.download(outs[0])


def cost_line(job_key: str, prompt: str):
    job = ss.jobs[job_key]
    usd = hf().estimate_usd(job["endpoint"], {"prompt": prompt, **job["params"]})
    st.caption(f"Estimated Higgsfield cost: ${usd} per render (charged to your Higgsfield balance)." if usd else
               "Cost estimate unavailable for this endpoint; check your Higgsfield console.")


def shoot_name(s: dict) -> str:
    return f"{s.get('model', '?')} in {s.get('outfit', '?')} ({s.get('location', '?')})"


def need(*keys) -> bool:
    missing = [k for k in keys if not ss.shoot.get(k)]
    if missing:
        st.warning("Finish the earlier step first: " + ", ".join(missing).replace("_", " ") + ".")
        return False
    return True


# ------------------------------------------------------------------ steps
def step_setup():
    theme.title_bar("STEP 02 - PICK THE LOOK")
    with st.container(border=True, key="win_3"):
        c1, c2, c3 = st.columns(3)
        with c1:
            m, m_imgs, m_notes = pick_images("Models", "Model", "model")
        with c2:
            o, o_imgs, o_notes = pick_images("Outfits", "Outfit", "outfit")
        with c3:
            loc, l_imgs, l_notes = pick_images("Locations", "Location", "loc")
        extra = st.text_area("Anything else? (styling, jewellery, mood, occasion)", height=80)
        if st.button("✔ CONFIRM LOOK", type="primary"):
            if not (m and o and loc):
                st.error("Name the model, outfit and location.")
            elif not o_imgs:
                st.error("Rule 0: no outfit photo = no shoot. Add outfit photos.")
            else:
                ss.shoot = {"model": m, "outfit": o, "location": loc, "model_imgs": m_imgs[:2], "outfit_imgs": o_imgs[:8],
                            "loc_imgs": l_imgs[:2], "notes": f"MODEL NOTES:\n{m_notes}\n\nOUTFIT NOTES:\n{o_notes}\n\n"
                            f"LOCATION NOTES:\n{l_notes}\n\nUSER NOTES:\n{extra}"}
                st.success(f"Shoot set: {shoot_name(ss.shoot)}. Go to step 03.")


def step_sheet():
    theme.title_bar("STEP 03 - CHARACTER SHEET")
    if not need("outfit_imgs"):
        return
    s = ss.shoot
    with st.container(border=True, key="win_4"):
        st.write(f"**{shoot_name(s)}** - one 16:9 image, 3 panels on soft grey: front headless, back headless, face close-up.")
        if st.button("✎ CLAUDE: WRITE THE SHEET PROMPT"):
            with st.spinner("Claude is studying the outfit..."):
                s["sheet_prompt"] = claude().ask(
                    studio.rules_context("image-shots.md", "higgsfield-playbook.md"),
                    f"Write the Seedream prompt for the CHARACTER SHEET of this shoot. Images attached in order: model "
                    f"photos first, then outfit photos.\n{s['notes']}\nReturn ONLY the prompt text, under 1500 characters.",
                    s["model_imgs"] + s["outfit_imgs"][:6],
                ).strip()
        if s.get("sheet_prompt"):
            s["sheet_prompt"] = st.text_area("Prompt (edit freely)", s["sheet_prompt"], height=200)
            cost_line("character_sheet", s["sheet_prompt"])
            if st.button("▶ HIGGSFIELD: RENDER SHEET (1 output)", type="primary"):
                try:
                    s["sheet"] = render("character_sheet", s["sheet_prompt"], s["model_imgs"] + s["outfit_imgs"])
                except Exception as e:  # noqa: BLE001
                    st.error(str(e))
        if s.get("sheet"):
            st.image(s["sheet"], use_container_width=True)
            c1, c2 = st.columns(2)
            if c1.button("🔍 CLAUDE: CHECK AGAINST OUTFIT"):
                with st.spinner("Checking..."):
                    s["sheet_review"] = claude().ask(
                        studio.rules_context("image-shots.md"),
                        "First image is the generated character sheet, the rest are the real outfit photos. List every "
                        "difference in outfit, embroidery, fabric, styling and panel layout, then suggest ONE fix.",
                        [studio.to_jpeg(s["sheet"])] + s["outfit_imgs"][:6], 1500)
            c2.download_button("💾 SAVE SHEET", s["sheet"], f"{shoot_name(s)} - character-sheet.jpg")
            if s.get("sheet_review"):
                st.markdown(s["sheet_review"])
            if st.checkbox("I approve this character sheet", value=s.get("sheet_ok", False)):
                s["sheet_ok"] = True


def step_drafts():
    theme.title_bar("STEP 04 - IMAGE DRAFTS (4:5, 1k)")
    if not need("sheet_ok"):
        return
    s = ss.shoot
    with st.container(border=True, key="win_5"):
        n = st.slider("How many shots in the carousel plan?", 3, 8, 5)
        if st.button("✎ CLAUDE: PLAN THE SHOTS"):
            with st.spinner("Planning the shot list..."):
                txt = claude().ask(
                    studio.rules_context("image-shots.md", "higgsfield-playbook.md"),
                    f"Plan {n} 4:5 image shots for this shoot. The first image is the approved character sheet (the anchor), "
                    f"then the outfit photos, then location photos.\n{s['notes']}\nReturn a JSON list of objects "
                    '{"title": "...", "prompt": "..."} in a ```json block. Each prompt under 1500 characters.',
                    [studio.to_jpeg(s["sheet"])] + s["outfit_imgs"][:5] + s["loc_imgs"], 6000)
                try:
                    s["shots"] = [{"title": d["title"], "prompt": d["prompt"]} for d in extract_json(txt)]
                except Exception:  # noqa: BLE001
                    st.error("Claude's plan could not be read. Try again.")
        refs = [studio.to_jpeg(s["sheet"])] + s["outfit_imgs"] + s["loc_imgs"]
        for i, shot in enumerate(s.get("shots", [])):
            with st.expander(f"img-{i + 1:02d} · {shot['title']}", expanded=not shot.get("draft")):
                shot["prompt"] = st.text_area("Prompt", shot["prompt"], key=f"p{i}", height=150)
                if st.button(f"▶ RENDER DRAFT img-{i + 1:02d}", key=f"r{i}"):
                    try:
                        shot["draft"] = render("image_draft", shot["prompt"], refs)
                    except Exception as e:  # noqa: BLE001
                        st.error(str(e))
                if shot.get("draft"):
                    st.image(shot["draft"], width=320)
                    if not studio.is_4x5(shot["draft"]):
                        w, h = studio.size_of(shot["draft"])
                        st.warning(f"Came out {w}x{h}, not 4:5. Posted images are never cropped: change the image "
                                   "endpoint/params in Advanced or pick a native 4:5 model.")
                    shot["picked"] = st.checkbox("Pick for final", value=shot.get("picked", False), key=f"k{i}")


def step_finals():
    theme.title_bar("STEP 05 - FINALS + LOGO")
    picked = [x for x in ss.shoot.get("shots", []) if x.get("picked")]
    if not picked:
        st.warning("Pick at least one draft in step 04.")
        return
    s = ss.shoot
    refs = [studio.to_jpeg(s["sheet"])] + s["outfit_imgs"] + s["loc_imgs"]
    with st.container(border=True, key="win_6"):
        st.write("Each picked draft is re-rendered at the highest quality, then the logo goes bottom-centre (190 px wide, "
                 "bottom edge y=1270). Raise it in 40 px steps if it covers embroidery.")
        for i, shot in enumerate(picked):
            st.markdown(f"**final-img-{i + 1:02d} · {shot['title']}**")
            if st.button(f"▶ RENDER FINAL {i + 1:02d}", key=f"f{i}"):
                try:
                    shot["final"] = render("image_final", shot["prompt"], [shot["draft"]] + refs)
                except Exception as e:  # noqa: BLE001
                    st.error(str(e))
            if shot.get("final"):
                raise_n = st.slider("Raise logo (40 px steps)", 0, 4, 0, key=f"rl{i}")
                try:
                    out, pos = studio.stamp_logo(shot["final"], raise_n)
                    st.image(out, width=360)
                    st.caption(f"Logo at x={pos['x']}, y={pos['y']}, {pos['width']}x{pos['height']} px")
                    st.download_button("💾 DOWNLOAD 1080x1350", out, f"{i + 1:02d} - {shot['title']}.jpg", key=f"d{i}")
                except ValueError as e:
                    st.error(str(e))


def step_reels():
    theme.title_bar("STEP 06 - REEL PROMPTS (Seedance 2.5, 9:16)")
    if not need("sheet_ok"):
        return
    s = ss.shoot
    with st.container(border=True, key="win_7"):
        st.write("Reels are generated by you in the Higgsfield app. Claude writes the prompts and tells you what to attach.")
        secs = st.select_slider("Reel length (seconds)", [8, 10, 15, 20, 30], 15)
        ref = st.file_uploader("Optional reference reel / frames to copy the pacing from", type=["png", "jpg", "jpeg"], accept_multiple_files=True)
        if st.button("✎ CLAUDE: WRITE REEL PROMPTS"):
            with st.spinner("Directing..."):
                s["reels"] = claude().ask(
                    studio.rules_context("reel-direction.md", "higgsfield-seedance-prompt-writer.md", "higgsfield-acting-director.md"),
                    f"Write 2 Seedance 2.5 reel prompts ({secs}s, 9:16) for this shoot. First image is the approved character "
                    f"sheet, then the outfit photos, then any reference frames.\n{s['notes']}\nFor each: settings, which "
                    "files to attach in which order, then the prompt in a code block.",
                    [studio.to_jpeg(s["sheet"])] + s["outfit_imgs"][:4] + [studio.to_jpeg(f.getvalue()) for f in ref or []][:4], 8000)
        if s.get("reels"):
            st.markdown(s["reels"])
            st.download_button("💾 SAVE PROMPTS", s["reels"], f"{shoot_name(s)} - reel prompts.md")


def step_caption():
    theme.title_bar("STEP 07 - CAPTION + SCORE")
    if not need("sheet_ok"):
        return
    s = ss.shoot
    with st.container(border=True, key="win_8"):
        if st.button("✎ CLAUDE: WRITE CAPTIONS"):
            titles = ", ".join(x["title"] for x in s.get("shots", []) if x.get("picked"))
            with st.spinner("Writing..."):
                s["caption"] = claude().ask(
                    studio.rules_context("captions.md"),
                    f"Write caption.md for the shoot {shoot_name(s)}: the reel caption and the image/carousel caption, "
                    f"with target keywords, hashtags and alt text. Carousel slides: {titles or 'not picked yet'}.\n{s['notes']}",
                    [studio.to_jpeg(s["sheet"])], 3000)
        if s.get("caption"):
            s["caption"] = st.text_area("caption.md", s["caption"], height=320)
            st.download_button("💾 SAVE caption.md", s["caption"], "caption.md")

        st.markdown("---\n**Your score (1-5)**")
        axes = ["Character consistency", "Camera Movement", "Outfit and Embroidery / Design Consistency",
                "Font Colour Palette", "Lighting", "Character Movement"]
        scores = {a: st.slider(a, 1, 5, 3, key=f"s_{a}") for a in axes}
        note = st.text_area("Notes for next time")
        md = f"# Generation score - {shoot_name(s)}\nDate: {date.today()}\n\n| Axis | Your score |\n|---|---|\n" + \
             "\n".join(f"| {a} | {v} |" for a, v in scores.items()) + f"\n\nNotes: {note}\n"
        st.download_button("💾 SAVE generationScore.md", md, "generationScore.md")


def advanced():
    theme.title_bar("CONTROL PANEL")
    with st.container(border=True, key="win_9"):
        st.write("Higgsfield API endpoints used for each job. Change these if Higgsfield renames a model or you want "
                 "a different one (see docs.higgsfield.ai for endpoint ids and parameters).")
        for k, job in ss.jobs.items():
            st.markdown(f"**{job['label']}**")
            job["endpoint"] = st.text_input("Endpoint", job["endpoint"], key=f"ep_{k}")
            raw = st.text_area("Extra JSON parameters", json.dumps(job["params"]), key=f"pa_{k}", height=70)
            try:
                job["params"] = json.loads(raw)
            except json.JSONDecodeError:
                st.error("Not valid JSON; keeping the previous value.")
        ss.refs_field = st.text_input("Reference images field name", ss.refs_field)
        if st.button("↺ RESET TO DEFAULTS"):
            ss.jobs = copy.deepcopy(studio.DEFAULT_JOBS)
            st.rerun()


# ------------------------------------------------------------------ main
STEPS = {
    "02 · Pick the look": step_setup,
    "03 · Character sheet": step_sheet,
    "04 · Image drafts": step_drafts,
    "05 · Finals + logo": step_finals,
    "06 · Reel prompts": step_reels,
    "07 · Caption + score": step_caption,
    "⚙ Control panel": advanced,
}

if not signed_in():
    landing()
else:
    with st.sidebar:
        st.markdown("### 🦚 MIRAYA")
        st.caption(f"Signed in · Claude: {ss.claude_model} · Higgsfield: key …{ss.hf_key[0][-4:]}")
        page = st.radio("Go to", list(STEPS), label_visibility="collapsed")
        s = ss.shoot
        done = 1 + bool(s.get("outfit_imgs")) + bool(s.get("sheet_ok")) + any(x.get("draft") for x in s.get("shots", [])) \
            + any(x.get("final") for x in s.get("shots", [])) + bool(s.get("reels")) + bool(s.get("caption"))
        theme.progress(done, len(FLOW))
        if st.button("⏻ LOG OFF"):
            for k in list(ss.keys()):
                del ss[k]
            st.rerun()
    st.markdown('<div class="hero" style="font-size:1.3rem">MIRAYA STUDIO</div>', unsafe_allow_html=True)
    STEPS[page]()
