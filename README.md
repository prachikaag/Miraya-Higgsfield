# Miraya x Higgsfield - Content Studio

AI-generated Instagram reels and image posts for **Miraya** (@miraya_india, B-35 Planet Mall, Siliguri),
made with Higgsfield and run by Claude Code through the `miraya-content-studio` skill
(`.claude/skills/miraya-content-studio/`).

**Already set up?** Open Claude Code in this folder and say, for example:
> Create assets for Ria in the brown co-ord set at Garden outside Palace

Claude follows the run rules below step by step and stops at every gate for your confirmation.
New to this project? Start with **Getting started** just below.

---

## Getting started (for someone new)

### What you need
| Requirement | Why |
|---|---|
| A **Mac** (macOS) | the helper script uses macOS tools to resize images, stamp the logo and read videos |
| **Git** | to clone the project (check: `git --version`) |
| **Python 3** | runs the helper script (check: `python3 --version`) |
| **Xcode Command Line Tools** | provides `swiftc`, used once to build the media helper (install: `xcode-select --install`) |
| **Claude Code** | runs the agent and its skills ([install guide](https://docs.claude.com/en/docs/claude-code)) |
| A **Higgsfield** account | where images and reels are generated; Seedance needs a Plus plan or higher |
| Access to this GitHub repo | if the repo is private, ask the owner to add you as a collaborator |

No ffmpeg, Pillow or other installs are needed.

### Step 1 - Clone the project
```bash
git clone https://github.com/prachikaag/Miraya-Higgsfield.git "Miraya<>Higgsfield"
cd "Miraya<>Higgsfield"
```
The folder can have any name; keep the quotes if the name has special characters.

### Step 2 - Open Claude Code in the project folder
```bash
claude
```
The two project skills load automatically from `.claude/skills/`:
- `miraya-content-studio` - the whole shoot pipeline (character sheet, drafts, finals, logo, captions, scores)
- `miraya-higgsfield-models` - which Higgsfield model is used for which job

Check they are there: type `/` in Claude Code and look for both names, or ask
"which skills do you have for Miraya?".

### Step 3 - Connect Higgsfield to Claude
1. In Claude (claude.ai, **Settings -> Connectors**), add the **Higgsfield** connector and sign in to your
   Higgsfield account.
2. In Claude Code, type `/mcp` and check that Higgsfield shows as connected.
3. Ask Claude: "check my Higgsfield balance and workspace". If you have several workspaces, tell Claude
   which one to use.
The connector can read models, credits and finished generations but **cannot start generations**: Claude
writes each job, you run it in the Higgsfield app, then say **"pull"** and Claude downloads the results.

### Step 4 - Check the project is ready
```bash
python3 .claude/skills/miraya-content-studio/scripts/miraya.py scan
```
This lists every input folder and flags what is missing. The first command that handles images or videos
builds the media helper once (about 30 seconds); after that it is instant.

### Step 5 - Add your inputs to `References/`
At minimum, for one shoot:
1. **Model** in `References/Models/<Name>/`: a 16:9 model sheet (front and back without face, close-up with
   face) in a plain white half-sleeve tee and blue denim, or your own photos of the model.
   No model photos? Claude can generate a new model with you (Step 1 of the run rules).
2. **Outfit photos** in `References/Outfits/<outfit name>/` (front, back, embroidery close-ups, plus any
   jewellery / shoe / hairstyle photos). Required: outfits are never invented.
3. **Location photos** in `References/Locations/<location>/`, or let Claude generate one.
4. Optional: pose references, a reference reel, font files. Colours are already in `References/colorPallete.md`.

### Step 6 - Run your first shoot
Say: *"Create assets for `<Model>` in the `<outfit>` at `<location>`"* and follow the gates in the run rules.

### Step 7 - Keep it up to date
- Get the latest skills and data: `git pull`.
- Share improvements back: commit and push to `main` (or ask Claude to "commit to git").
- After posting, share the post's numbers with Claude so `Performance/` stays current.

### Optional - use the skills in the Claude app (outside Claude Code)
Package them and upload each `.skill` file in Claude (**Settings -> Capabilities -> Skills**):
```bash
cd .claude/skills
zip -qr ~/Downloads/Miraya-Content-Studio.skill miraya-content-studio -x "*.DS_Store" "*/.bin/*"
zip -qr ~/Downloads/Miraya-Higgsfield-Models.skill miraya-higgsfield-models -x "*.DS_Store"
```
The helper script (logo, resizing, pulling files) only runs in Claude Code on a Mac.

### Good to know
- If the project sits in an iCloud-synced folder (e.g. Desktop with "Optimise Mac Storage"), files can show as
  cloud placeholders; they download when opened.
- `.claude/settings.local.json` is personal and never committed.

---

## Run rules (step by step asset generation)

Every step is a **gate**: Claude shows you the result and waits for your "yes" or your corrections
before moving on. Nothing is skipped.

### Rule 0 - The outfit is never invented
The outfit always comes from the photos in `References/Outfits/<outfit>/`. Its design, handwork and
embroidery (motifs, placement, density, thread colour), the flow and drape of the fabric, and its texture
and sheen must stay identical in every image and reel. No outfit photo = no shoot.

### Step 1 - Confirm Model, Location and Outfit
Claude lists what is in `References/` and asks:
- **Model** - an existing one from `References/Models/`, or generate a new one?
- **Location** - an existing one from `References/Locations/`, or generate a new one?
- **Outfit** - which folder in `References/Outfits/` (always an existing photo).

New models are made with Soul 2.0 as a **16:9 model sheet with 3 panels**: (1) full-length front without the
face, (2) full-length back without the face, (3) close-up front with the face. The model always wears a
**plain white half-sleeve tee, blue denim jeans and white sneakers** (only in `References/Models/`; the outfit
comes in at the character sheet). You describe her (ethnicity, height, weight, hair, eyes, complexion) and
Claude writes it into `References/Models/<Name>/model.md`. New locations are made with Soul
Cinema. A newly generated model or location is shown to you first and saved into `References/` only after
you approve it.

**No batching unless you ask:** every image and video generation runs as 1 output. Ask for a batch
(e.g. "groups of 4") when you want variations to pick from.
Claude also confirms the outfit category (e.g. Coord Set with Pants), then creates the shoot folders.

### Step 2 - Character sheet (confirm before anything else)
Saved to `Generations/Sample Generation/<Model> in <Outfit> (<Location>)/CharacterSheet/`.
The model wears the outfit from `References/Outfits/` (never the white tee + denim of her model photos).
Runs as 1 output (ask for a batch if you want options). One image on a **neutral soft grey background** with **3 panels**:
1. Full-length **front** view of the model in the outfit, **with shoes and jewellery, without the head**
2. Full-length **back** view in the outfit, **with shoes and jewellery, without the head**
3. **Close-up front** view **with the head**: face, hairstyle, earrings, necklace, bangles, bindi, makeup and outfit

The sheet also fixes the **styling**: jewellery (earrings, necklace, bangles and how many, rings, tikka,
nose ring, anklets), shoes, hairstyle and hair accessories, bindi, makeup, nails / mehendi. Put any jewellery,
shoe or hairstyle photos in the outfit folder; if there are none, Claude proposes a styling set for you to approve.
Once the sheet is confirmed, **none of these change in any image or reel.**

Claude checks it against the outfit photos and the agreed styling (pieces, colours, embroidery placement,
fabric texture and drape, jewellery, shoes, hairstyle) and fixes one detail at a time until you confirm it.
Everything after this uses the sheet as its anchor.

### Step 3 - Pose and video references
Claude asks whether you have:
- **Pose references** for the image shots -> drop them in `References/Pose reference for still shots/<Category>/`
- **A reference reel** for the video -> drop it in `References/VideoReference/<Category>/`

If you provide them, Claude studies each one for **physics** (how fabric, dupatta, hair and objects move),
**movement**, **location**, **lighting**, **camera angles**, **camera movement**, **facial expressions** and
**pacing**, then shows you the study and the shot list. If not, it uses the category defaults.

### Step 4 - Low-quality drafts in Sample Generation
Drafts are generated cheaply into `Generations/Sample Generation/<Shoot>/`:
- Images: 4:5, 1k (latest Seedream)
- Reels: 9:16, 480p draft (Seedance 2.5)

Claude reviews them, then shows you a numbered list. **You pick the ones you like.**
Drafts never get the logo and never go to Instagram Ready Shots.
The logo is only ever added to files in `Instagram Ready Shots`: never on character sheets or anything else.

### Step 5 - Highest-quality finals in Instagram Ready Shots
Only the picked drafts are made at the highest quality, then delivered to
`Generations/Instagram Ready Shots/<Shoot>/`:

| | Reels / videos | Images |
|---|---|---|
| Ratio | **9:16** | **4:5** |
| Rendered at | **you choose 4k or 1080p** (Claude asks before every final reel, showing your credits), high bitrate; the approved draft take is finalized as is | Seedream at its highest resolution (re-rendered from the approved draft) |
| Delivered at | 1080 x 1920 | 1080 x 1350 |
| Logo | bottom centre, bottom edge at y = 1460, 200 px wide | bottom centre, bottom edge at y = 1270, 190 px wide (moved up in 40 px steps if it covers embroidery) |
| Caption | reel caption in `caption.md` only (never on the video) | image / carousel caption in `caption.md` only (never on the image) |

Logo rules in full: `.claude/skills/miraya-content-studio/references/logo-spec.md`.
Colours always come from `References/colorPallete.md`.

### Performance data
The old posts in `History/` are low quality, so they are used **only for their numbers**: Claude never copies
their look. The goal of every new post is to beat the old baselines (about 208 reach, 5-7 likes, almost no
saves per post). If you like a specific old shot, tell Claude and it is added to `Performance/liked-shots.md`;
only those can be used as design references. **Anything in `References/` always takes precedence over History**
(and over the performance rules and liked shots): if they disagree, Claude follows the reference and tells you.
Claude plans every shoot and caption with `Performance/insights.md`, built from Miraya's real Instagram results
(clean photos beat graphic templates, faces and two-model shots win, one look = one carousel, reels and
collabs bring new followers). After posting, share the numbers (or a new Instagram export) so the file stays current.

### Step 6 - Score it
Claude fills its own score in `generationScore.md`. You add yours (1-5) for: Character consistency,
Camera Movement, Outfit and Embroidery / Design Consistency, Font Colour Palette, Lighting, Character Movement.
Your scores become rules in `Generations/_learnings.md`, which Claude reads before every new shoot.

---

## Folder definitions

### Top level
| Folder / file | What it is | Who fills it |
|---|---|---|
| `References/` | **Inputs** for every shoot: models, outfits, locations, pose and video references, colours, fonts. Highest priority after your own instructions | you (Claude adds approved new models / locations) |
| `Logo/` | the Miraya logo used on every Instagram-ready asset | you; Claude generates the tagline-free version |
| `Generations/` | **Outputs**: drafts and finals for every shoot, plus learnings from your scores | Claude |
| `History/` | the old Instagram account content (posts, reels, stories, May-Aug 2025). **Performance data only, never a design reference** | imported once from the Instagram export |
| `Performance/` | what the old numbers say and the rules that follow; read by Claude when planning and captioning | Claude, updated with new results |
| `.claude/skills/` | the two skills that make up the agent | maintained with Claude |
| `README.md` | this guide | |

### `References/` (inputs)
| Folder / file | Definition |
|---|---|
| `Models/<Name>/` | one model: `model.md` (her description) + her 16:9 model sheet in a white tee + blue denim (or real photos). `_candidates/` = unpicked generations. The face and body are locked to these; the clothes never carry over |
| `Outfits/<outfit name>/` | photos of one outfit: front, back, embroidery / handwork close-ups, optional `details.txt` (fabric, handwork) and styling photos (jewellery, shoes, hair). The outfit is never changed |
| `Locations/<location>/` | photos of one set or location (layout, light, mood) |
| `Pose reference for still shots/<Category>/` | example poses / framings for the 4:5 images of that category. Only pose and framing are used, never the face or outfit |
| `VideoReference/<Category>/` | example reels for that category: Claude studies their pacing, camera, movement and physics, then rebuilds every shot with your model and outfit |
| `colorPallete.md` | the brand colour palette (names + hex + use). The only source of colours for text, graphics and prompts |
| `Fonts/English/`, `Fonts/Hindi/` | font files (.ttf / .otf) for any text added to covers |
A **category** is a style of outfit or reel (e.g. `Coord Set with Pants`, `Corset and Dhoti Skirt`); name the
folder after it and Claude matches it to the outfit.

### `Generations/` (outputs)
| Folder / file | Definition |
|---|---|
| `_learnings.md` | rules learned from your scores, read before every shoot |
| `Sample Generation/<Model> in <Outfit> (<Location>)/` | the working area of one shoot |
| `.../prompts.md` | the shoot's record: gate log, lock notes (identity, outfit, styling, location), reference study, shot list, every Higgsfield job and the review of each result |
| `.../CharacterSheet/` | the 3-panel character sheet (16:9, soft grey, no logo) |
| `.../ImageGenerations/` | image drafts (`img-01`, 1k) and the high-quality finals of picked drafts (`final-img-01`) |
| `.../VideoGenerations/` | reel drafts (`reel-01`, 480p) and the finals of picked drafts (`final-reel-01`, 4k or 1080p) |
| `Instagram Ready Shots/<Model> in <Outfit> (<Location>)/` | only approved, post-ready files of that shoot |
| `.../ImageGenerations/` | 1080x1350 (4:5) images with the logo, numbered in carousel order |
| `.../VideoGenerations/` | 1080x1920 (9:16) reels with the logo |
| `.../caption.md` | the reel caption and the image / carousel caption, with keywords, hashtags and alt text |
| `.../generationScore.md` | Claude's self-score and your 1-5 score on the six axes |
The folders named `Name in Outfit (Location)` and `Name in Outfir (Location2)` are templates only.

### `History/` and `Performance/`
| Folder / file | Definition |
|---|---|
| `History/index.csv` | one row per old asset: file, date, caption, music, collaborators, reach, likes, saves, shares, profile visits |
| `History/Instagram/Posts|Reels|Stories|Archived Posts/<YYYY-MM>/` | the old media, renamed with its posting date |
| `Performance/insights.md` | findings, baselines to beat and the rules for images, reels and captions |
| `Performance/posts.csv` | the 43 old posts ranked by reach, tagged by format and shot type |
| `Performance/reels.csv`, `account.md` | old reels (captions, music, collaborators) and account-level reach and audience |
| `Performance/contact-sheets/` | all old posts in rank order, for checking the data |
| `Performance/liked-shots.md` | old shots you approve as design references (empty until you add some) |

### `.claude/skills/` (the agent)
| Folder / file | Definition |
|---|---|
| `miraya-content-studio/SKILL.md` | the run rules Claude follows |
| `miraya-content-studio/references/` | brand guide, logo spec, captions, character sheet + image shot guide, reel direction, the Higgsfield Seedance prompt writer and acting director, feedback loop |
| `miraya-content-studio/scripts/` | `miraya.py` (helper commands) and `media.swift` (image / video processing, built automatically) |
| `miraya-content-studio/templates/` | starting files for each shoot (prompts, caption, score, learnings) |
| `miraya-higgsfield-models/registry.md` | which Higgsfield model does which job, with verified settings |

---

## Higgsfield

- Which model does which job lives in one file, maintained by its own skill
  (`.claude/skills/miraya-higgsfield-models/registry.md`):

  | Job | Model | Ratio |
  |---|---|---|
  | New characters | Soul 2.0 | 16:9 model sheet, 3 panels (never posted; white tee + blue denim) |
  | Locations from scratch | Soul Cinema | 9:16 + 16:9 (reference photos only, never posted) |
  | Character sheet | Seedream, always the latest (now 5.0 Pro) | 16:9, 3 panels |
  | Image shots | Seedream, always the latest | 4:5 straight from the model (1080x1350 size, being tested) |
  | Edits | Seedream, always the latest | keeps the image's size |
  | Videos / reels | Seedance 2.5 | 9:16 |

  Posted images and reels are never cropped, trimmed or outpainted. To change a model just say e.g.
  "use X for locations" or "check the Higgsfield models".
- The connected Higgsfield MCP can read models, credits and finished generations but **cannot start
  generations**. Claude gives you each job ready to paste (model, settings, ratio, which files to attach in
  which order, prompt). Run it in Higgsfield, say **"pull"**, and Claude downloads, reviews and files the results.
- Credits are checked before every batch. For final reels Claude always asks **4k or 1080p**: 4k costs far
  more credits but downscales sharper; 1080p already matches Instagram's 1080x1920.

## Helper commands (Claude runs these; you can too)

```
python3 .claude/skills/miraya-content-studio/scripts/miraya.py scan
python3 .claude/skills/miraya-content-studio/scripts/miraya.py new-shoot "Ria" "brown co-ord set" "Garden outside Palace"
python3 .claude/skills/miraya-content-studio/scripts/miraya.py pull "<Shoot>" sheet|image|video|final-image|final-video <url...>
python3 .claude/skills/miraya-content-studio/scripts/miraya.py pull-model "<Name>" <url...>
python3 .claude/skills/miraya-content-studio/scripts/miraya.py pick-model "<Name>" "<candidate file>"
python3 .claude/skills/miraya-content-studio/scripts/miraya.py promote "<Shoot>" <final files in order>
python3 .claude/skills/miraya-content-studio/scripts/miraya.py relogo "<Shoot>" "<file>" --raise 1
python3 .claude/skills/miraya-content-studio/scripts/miraya.py check
python3 .claude/skills/miraya-content-studio/scripts/miraya.py scores
python3 .claude/skills/miraya-content-studio/scripts/miraya.py frames "<video>" [out_dir] [fps]
```
Needs only macOS with Python 3 and the Xcode Command Line Tools (`swiftc`). No ffmpeg required.

---

## Web app: Video generator via Higgsfield (Streamlit)

`streamlit_app.py` is a browser version of this studio (lime-yellow, modern UI) with a landing page that walks through the whole flow.
Every visitor signs in with **their own** keys, so all prompts and renders are paid from their accounts:
- **Claude**: an Anthropic API key from console.anthropic.com (API credits; a Claude.ai chat plan can't be used by other apps).
- **Higgsfield**: an API Key ID + Secret from console.higgsfield.ai (charged to their Higgsfield API balance).

Keys stay in the browser session only; they are never saved or logged. Steps: pick the look -> character sheet ->
4:5 image drafts -> finals with the logo (1080x1350) -> Seedance reel prompts -> captions + score. Results are
downloaded from the app (the server keeps nothing).

**Run locally:** `pip install -r requirements.txt` then `streamlit run streamlit_app.py`.
**Deploy:** share.streamlit.io -> New app -> this repo, branch `main`, main file `streamlit_app.py`. No secrets needed.
Higgsfield endpoint ids and parameters are editable in the app's **Control panel** if Higgsfield renames a model.
