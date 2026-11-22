# Miraya x Higgsfield - Content Studio

AI-generated Instagram reels and image posts for **Miraya** (@miraya_india, B-35 Planet Mall, Siliguri),
made with Higgsfield and run by Claude Code through the `miraya-content-studio` skill
(`.claude/skills/miraya-content-studio/`).

**How to start:** open Claude Code in this folder and say, for example:
> Create assets for Ria in the brown co-ord set at Garden outside Palace

Claude follows the run rules below step by step and stops at every gate for your confirmation.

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

New models are made with Soul 2.0 and new locations with Soul Cinema. A newly generated model or location is shown to you first and saved into `References/` only after you approve it.
Claude also confirms the outfit category (e.g. Coord Set with Dhoti), then creates the shoot folders.

### Step 2 - Character sheet (confirm before anything else)
Saved to `Generations/Sample Generation/<Model> in <Outfit> (<Location>)/CharacterSheet/`.
One image on a **neutral soft grey background** with **3 panels**:
1. Full-length **front** view of the model in the outfit, **with shoes and jewellery, without the head**
2. Full-length **back** view in the outfit, **with shoes and jewellery, without the head**
3. **Close-up front** view **with the head**: face, hairstyle, earrings, necklace, bangles, bindi, makeup and outfit

The sheet also fixes the **styling**: jewellery (earrings, necklace, bangles and how many, rings, tikka,
nose ring, anklets), shoes, hairstyle and hair accessories, bindi, makeup, nails / mehendi. Put any jewellery,
shoe or hairstyle photos in the outfit folder; if there are none, Claude proposes a styling set for you to approve.
Once the sheet is confirmed, **none of these change in any image or reel.**

Claude checks it against the outfit photos and the agreed styling (pieces, colours, embroidery placement,
fabric texture and drape, jewellery, shoes, hairstyle)
and fixes one detail at a time until you confirm it. Everything after this uses the sheet as its anchor.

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
(and over the performance rules and liked shots): if they disagree, Claude follows the reference and tells you. Claude plans every shoot and caption with
`Performance/insights.md`, built from Miraya's real Instagram results (clean photos beat graphic templates, faces and two-model shots win, one look = one carousel, reels and
collabs bring new followers). After posting, share the numbers (or a new Instagram export) so the file stays current.

### Step 6 - Score it
Claude fills its own score in `generationScore.md`. You add yours (1-5) for: Character consistency,
Camera Movement, Outfit and Embroidery / Design Consistency, Font Colour Palette, Lighting, Character Movement.
Your scores become rules in `Generations/_learnings.md`, which Claude reads before every new shoot.

---

## Folder map

```
References/                         INPUTS
  Models/<name>/                    model photos (face front, 3/4, profile, full-length)
  Outfits/<outfit>/                 outfit photos: front, back, embroidery close-ups (+ optional details.txt)
  Locations/<location>/             location photos
  Pose reference for still shots/<Category>/   pose references for 4:5 images
  VideoReference/<Category>/        reference reels
  colorPallete.md                   brand colours - the only colour source
  Fonts/English, Fonts/Hindi        font files for text overlays
Logo/
  Studio-Project_optimized_500.png  master logo
  miraya-logo-no-tagline.png        generated automatically (tagline removed) - used on every asset

History/                            PAST CONTENT - performance data only, never a design reference
  index.csv                         every asset with date, caption, music, collaborators, metrics
  Instagram/Posts|Reels|Stories|Archived Posts/<YYYY-MM>/
Performance/                        WHAT WORKED (read by Claude while planning and writing captions)
  insights.md                       findings + rules for images, reels, captions
  posts.csv, reels.csv, account.md  the data behind them; contact-sheets/ = all posts ranked
  liked-shots.md                    old shots you approve as design references (empty until you add some)

Generations/                        OUTPUTS
  _learnings.md                     rules learned from your scores
  Sample Generation/<Model> in <Outfit> (<Location>)/
    prompts.md                      gate log, lock notes, reference study, every prompt, reviews
    CharacterSheet/                 3-panel sheet
    ImageGenerations/               drafts (img-01...) + 4k finals (final-img-01...)
    VideoGenerations/               drafts (reel-01...) + 4k / 1080p finals (final-reel-01...)
  Instagram Ready Shots/<Model> in <Outfit> (<Location>)/
    ImageGenerations/               1080x1350 images with logo, numbered in carousel order
    VideoGenerations/               1080x1920 reels with logo
    caption.md                      reel caption + image / carousel caption, keywords, hashtags, alt text
    generationScore.md              Claude's score + your score
```
The folders named `Name in Outfit (Location)` and `Name in Outfir (Location2)` are templates only.

---

## Higgsfield

- Which model does which job lives in one file, maintained by its own skill
  (`.claude/skills/miraya-higgsfield-models/registry.md`):

  | Job | Model | Ratio |
  |---|---|---|
  | New characters | Soul 2.0 | 3:4 (reference photos only, never posted) |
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
python3 .claude/skills/miraya-content-studio/scripts/miraya.py promote "<Shoot>" <final files in order>
python3 .claude/skills/miraya-content-studio/scripts/miraya.py relogo "<Shoot>" "<file>" --raise 1
python3 .claude/skills/miraya-content-studio/scripts/miraya.py check
python3 .claude/skills/miraya-content-studio/scripts/miraya.py scores
python3 .claude/skills/miraya-content-studio/scripts/miraya.py frames "<video>" [out_dir] [fps]
```
Needs only macOS with Python 3 and the Xcode Command Line Tools (`swiftc`). No ffmpeg required.
