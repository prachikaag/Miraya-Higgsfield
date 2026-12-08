---
name: miraya-content-studio
description: >
  MIRAYA CONTENT STUDIO - the end-to-end pipeline for Miraya's Instagram content: AI reels (9:16) and
  image / carousel shots (4:5) made on Higgsfield, plus reel and carousel captions with target keywords
  and a generation score file that feeds back into the next shoot. Use WHENEVER the user wants a reel,
  video, photoshoot, image, carousel, post, lookbook, character sheet, caption, or Higgsfield / Seedance /
  Seedream / Soul prompt for Miraya, says "create assets", "new shoot", "generate for <model> in <outfit>",
  "pull my generations", "score / feedback on generations", or works in the Miraya<>Higgsfield folder.
  For store business questions (sales, suppliers, competitors) use miraya-2 instead.
---

# Miraya Content Studio

Turns the inputs in `References/` into Instagram-ready assets in `Generations/`, reliably and on-brand,
and gets better every shoot by reading the user's scores.

**Hard output rules (never break):**
- **Videos are PROMPT-ONLY (user rule, 2026-11-22).** Claude never generates, drafts, finalizes, pulls or
  re-renders a video through the Higgsfield MCP (no `generate_video`, `generate_video_batch`, `motion_control`,
  `upscale_video`, or `show_generations` for video). For reels Claude only (1) writes the Seedance prompt
  ready to paste, and (2) when the user pastes / drops the finished video, stamps the Miraya logo on it
  (`miraya.py add-video` then `promote`). Nothing else. Image generation through the MCP stays as is.
- Reels / videos: **9:16** (1080x1920 final).
- Portraits, image shots, carousel slides: **4:5** (1080x1350 final).
- Face of the model and the outfit (cut, colour, embroidery placement) are LOCKED to the references.
- **Styling is LOCKED by the confirmed character sheet:** jewellery (earrings, necklace, maang tikka, bangles +
  count, rings, nose ring, anklets), handbag (potli / clutch / bag), shoes, hairstyle + hair accessories, makeup,
  nails / mehendi never change between images and reels.
- **Accessories (user rule, 2026-11-22):** every proposed styling set includes accessories: **maang tikka,
  bangles and a handbag** (potli, clutch or bag matched to the outfit), plus earrings and shoes; necklace,
  rings, hair accessories as the outfit suits. **Never a bindi** unless the user asks for one in that request:
  prompts say "no bindi" (a bare forehead under the maang tikka).
- **Two wardrobes, never mixed:**
  - Model sheets in `References/Models/<Name>/` (new characters only, Soul 2.0, 16:9, 3 panels): the model
    always wears a **plain white half-sleeve crew-neck tee, blue denim jeans and plain white sneakers**, nothing
    else (no prints, logos, jewellery).
  - Everything in `Generations/Sample Generation/<Shoot>/` (character sheet, drafts, finals): the model wears
    the outfit from `References/Outfits/<outfit>/` exactly. The white tee and denim from the model photos
    never appear there; model photos are used for the face, hair, skin tone and build only.
- **No batching unless the user asks:** every image job runs as **1 output** (count 1) by default.
  Run several variations of the same job (count 2-4, or the same job N times) ONLY when the user explicitly asks
  for a batch / variations / "groups of N" in that request; that request covers only that job. Never batch on
  your own initiative (user rule, 2026-11-22).
- AI models never render text. All text, logo and fonts are added afterwards.
- **History is performance data only.** Take no design elements (sets, colours, poses, composition, graphics,
  grading, music, caption style) from `History/`; the old content is low quality and the goal is to beat its
  numbers (baselines in `Performance/insights.md`). Exception: shots the user lists in `Performance/liked-shots.md`.
- **Priority when sources disagree (highest first):**
  1. The user's instruction in the conversation.
  2. `References/` (model, outfit + styling, location, pose references, video references, `colorPallete.md`,
     fonts, logo). **Anything in References always takes precedence over History.**
  3. The skill's brand and production rules (`brand.md`, logo spec, ratios, locks).
  4. `Performance/insights.md` rules (derived from History's numbers): guidance, never above a reference.
     If a performance rule conflicts with a reference (e.g. a pose reference opens on a detail crop, the rule says
     open on a face), follow the reference and note the conflict in the shot list.
  5. `Performance/liked-shots.md`: only for the aspect the user liked, and only where References say nothing.
  6. `History/`: numbers only, never design.
- **Models come only from `.claude/skills/miraya-higgsfield-models/registry.md`.** Never pick one yourself.
- **The logo goes ONLY on files in `Generations/Instagram Ready Shots`.** Never on character sheets, drafts,
  finals masters or anything else in Sample Generation or References (the script refuses).
- **Miraya logo at the bottom centre of EVERY reel and image** in Instagram Ready Shots, exactly per
  `references/logo-spec.md` (applied automatically by `promote`). Report the logo x, y, width, height.
- **All colours come from `References/colorPallete.md`** (names + hex). Never from memory.
- No em dashes in captions or on-screen text.
- **Captions live ONLY in `caption.md`.** Never overlay caption text on any image or reel.

Project root = the folder that contains `References/` and `Generations/` (normally
`~/Desktop/Miraya<>Higgsfield`). Helper script: `python3 <skill>/scripts/miraya.py <command>` run from
the project root (see "Script" at the bottom).

---

## Bundle map (read what the step needs, not everything up front)

| File | Read when |
|---|---|
| `references/folder-contract.md` | Gate 1. What every input folder means, output folder + file naming |
| `references/brand.md` | Every shoot. Miraya identity, customer, visual style, fonts, voice |
| `References/colorPallete.md` (project file) | Every shoot. The only colour source for prompts, text, graphics |
| `references/logo-spec.md` | Promoting any asset. Logo size, position, safe zones, checks (reels + images) |
| `../miraya-higgsfield-models/registry.md` | Before writing ANY job: which model per job, verified params, 4:5 route. Changes go through the `miraya-higgsfield-models` skill |
| `references/higgsfield-playbook.md` | Before running/pulling an image generation or writing a reel prompt: quality tiers, ratio rules, job format |
| `references/image-shots.md` | Gate 1-2 lock notes + character sheet, Gate 4-5 4:5 still prompts |
| `references/reel-direction.md` | Writing any 9:16 reel prompt (Miraya-specific layer) |
| `references/higgsfield-seedance-prompt-writer.md` | ALWAYS before writing a Seedance prompt (full system, follow it) |
| `references/higgsfield-acting-director.md` | ALWAYS for the ACTING TASK block in every reel with a person |
| `references/captions.md` | Writing `caption.md` |
| `Performance/insights.md` (project file) | Gate 0, Gate 3, Gate 5: what performed on @miraya_india and the rules that follow (formats, shot types, carousel, reels, captions). Data in `Performance/posts.csv`, `reels.csv`, `account.md` |
| `History/` (project folder) | **Performance data only.** Old, low-quality posts / reels / stories with metrics (`History/index.csv`). Never a design reference, except shots the user approved in `Performance/liked-shots.md` |
| `references/feedback-loop.md` | Gate 0 and Gate 6. Scoring rubric and how learnings are applied |
| `templates/*` | Copy into the shoot folders |

---

## RUN RULES - gated, step by step (never skip a gate)

Every gate ends with a short message to the user and **waits for an explicit confirmation** ("yes", "go",
"looks good", or corrections). Record each gate's outcome in `Sample Generation/<Shoot>/prompts.md`
under "Gate log". If the user changes something at a gate, redo that gate before moving on.

**Outfit rule (absolute):** the outfit is ALWAYS taken from the provided outfit image(s) in
`References/Outfits/<outfit>/`. Never invent, redesign, simplify or "improve" an outfit. Design, handwork /
embroidery (motif, placement, density, thread colour), the flow and drape of the fabric, and its texture and
sheen must stay identical in every asset. No outfit image -> stop and ask for it.

### Gate 0 - Learn from past shoots (silent prep, no confirmation needed)
1. `python3 <skill>/scripts/miraya.py scores` and read `Generations/_learnings.md` (create from template if missing).
   Read `Performance/insights.md` ("Rules for generation") and note which rules apply to this shoot.
2. Note the 3-5 learnings that apply; weak axes (avg < 3.5) get an explicit countermeasure in the prompts.
3. `python3 <skill>/scripts/miraya.py scan`, read `References/colorPallete.md` (only colour source; empty -> ask).

### Gate 1 - Confirm Model, Location, Outfit (existing or new)
Ask in ONE message, listing what exists in `References/` (from `scan`):
- **Model:** use an existing one (`References/Models/<name>`) or generate a new one?
- **Location:** use an existing one (`References/Locations/<name>`) or generate a new one?
- **Outfit:** which folder in `References/Outfits/`. Outfits are never generated (see Outfit rule).
- **Styling:** any jewellery / handbag / shoe / hairstyle photos? (drop them in the outfit folder). If none,
  propose a styling set in words for the user to approve, always with **maang tikka, bangles (count per wrist)
  and a handbag** (potli / clutch / bag: type, colour, embellishment), plus earrings, shoes, hairstyle, makeup
  and metal tone; add a necklace, rings or hair accessories where the outfit suits them. Styling photos the user
  provides win over these defaults.
  **No bindi unless the user asks for one** (never add or propose it on your own; prompts say "no bindi").
Then look at every chosen reference image (Read them) and confirm back what you see in 2-3 lines.
- **New model** -> ask for the name and the look (ethnicity, height, weight / build, hair, eyes, complexion +
  undertone, age). Write `References/Models/<Name>/model.md` (template `templates/model.md`: identity spec +
  the job). Generate a **model sheet**: Soul 2.0, **16:9**, one image with **3 panels** on neutral soft grey: (1) full-length
  front without the face (head out of frame), (2) full-length back without the face, (3) close-up front with
  the face; wearing a **plain white half-sleeve tee, blue denim jeans and plain white sneakers**; **1 output** (more only if the user asks). Pull with `miraya.py pull-model <Name> <urls>` (lands in
  `_candidates/`), check every candidate against the spec, show them, and on the user's pick run
  `miraya.py pick-model <Name> <file>`. Then the model counts as existing and the identity spec in `model.md`
  becomes the IDENTITY LOCK wording.
- **New location** -> generate 3-4 views from scratch (wide, mid, the spot she will stand on, a detail;
  **Soul Cinema** per the registry, each view in 9:16 and 16:9, 1 output each unless the user asks for variations), show them, the user picks, on approval save to
  `References/Locations/<new name>/`.
- Infer the **Category** (subfolder name shared by `Pose reference for still shots` and `VideoReference`) from
  the outfit; confirm it in the same message.
After confirmation: `python3 <skill>/scripts/miraya.py new-shoot "<Model>" "<Outfit>" "<Location>"`
(shoot = `<Model> in <Outfit> (<Location>)`; the template folders `Name in Outfit (Location)` / `Name in Outfir
(Location2)` are examples, never write into them), then write the **Lock Notes** in `prompts.md`
(format in `image-shots.md`): identity anchors, a full outfit breakdown (pieces, silhouette, neckline, sleeves,
hem, colours, fabric texture + sheen + weight + how it flows, every embroidery motif and WHERE it sits),
location anchors, and a **STYLING LOCK** (jewellery incl. maang tikka + bangles, handbag, shoes, hairstyle, makeup, nails, "no bindi"; from styling
photos if provided, else a proposed set the user approves; format in `image-shots.md`). Every later prompt
reuses these exact words.

### Gate 2 - Character sheet -> confirm
Generate into `Sample Generation/<Shoot>/CharacterSheet/` (exact prompt in `image-shots.md`):
**one image, neutral soft grey background, 3 panels side by side**
(The model wears the outfit from `References/Outfits/`, never the white tee + denim of her model photos.
Run it as **1 output**; batch only if the user asks.)
1. Full-length **front** view of the model in the outfit, **with shoes, jewellery and the handbag, head out of frame** (cropped at the neck).
2. Full-length **back** view in the outfit, **with shoes, jewellery and the handbag, head out of frame**.
3. **Close-up front** view **with the head**: face, maang tikka, hairstyle, earrings, necklace, makeup, bangles, outfit (head to waist); no bindi unless the user asked for one.
All jewellery, the handbag, shoes, hairstyle and other styling details from the STYLING LOCK appear on the sheet.
Model: **Seedream** (reference images) per the registry, 16:9, 2k. References: model photos + ALL outfit
photos (front, back, embroidery close-ups), within the model's reference limit (Seedream 5.0 Pro: 10).
2k because it is the identity and outfit anchor for everything after, so detail must be judgeable.
Check it yourself against the outfit photos and STYLING LOCK detail by detail (pieces, colour, embroidery
placement, fabric texture and drape, jewellery pieces + count + metal incl. maang tikka + bangles, handbag, shoes, hairstyle, no bindi, makeup, face), write the check in `prompts.md`, then show it to the user and **wait**.
Fix one detail per attempt (Seedream edit / inpaint per the registry, or attach a corrected crop) until confirmed. Nothing downstream starts from
an unconfirmed sheet. After confirmation rewrite the STYLING LOCK to describe exactly what the sheet shows.

### Gate 3 - Ask for pose + video references, then study them
Ask: "Do you have pose references for the image shots and/or a reference reel for the video? Drop them into
`References/Pose reference for still shots/<Category>/` and `References/VideoReference/<Category>/` (or paste
them here), or say 'use defaults'."
If provided, **study every one** (Read images; `miraya.py frames <video> <dir> 2` for videos, then Read frames)
and write a **Reference Study** in `prompts.md` covering, per reference:
- **Physics** - how fabric, dupatta, hair, petals / objects move, settle, weigh; speed in km/h; wind.
- **Movement of objects and people** - path, timing, which body part leads, where the motion stops.
- **Location** - set, foreground / midground / background layers, props, what stays in frame.
- **Lighting** - source, direction, hardness, Kelvin, haze %, shadows, how light changes over time.
- **Camera angles** - shot sizes, FOV deg (from the Seedance table), height, tilt.
- **Camera movement** - type, speed, start / end framing, cut points and timings, transitions.
- **Facial expressions + gaze** - what the face is doing and, per Acting Director, what task drives it.
- **Pacing / hook** - first 1.5s, beat drops, total length, shot count.
Then map it onto our shoot (what we keep, what we rebuild with our model / outfit / location).
No references -> use the category defaults in `image-shots.md` / `reel-direction.md` and say so.
Build the shot list on `Performance/insights.md`: clean photography only (no frames / collages / text cards),
carousel opens on a face, a two-model frame when the shoot has two models, one look = one 5-7 slide carousel,
one save-worthy craft / styling slide, reels hook with a face + motion in 1.5s and are written so a creator or
event can be added as a collab. When a rule is broken on purpose, say why. Never use a History shot as a
visual model for a shot unless it is listed in `Performance/liked-shots.md` (then only for what the user liked).
Show the study summary + the shot list (images + reel beats), listing which performance rules it follows,
and **wait** for confirmation.

### Gate 4 - Image drafts in Sample Generation + reel prompts -> user picks
**Images** (run through the Higgsfield MCP): write every job in `prompts.md` (job format in
`higgsfield-playbook.md`), using the **DRAFT tier**, every job as **1 output each** (6-8 image jobs = 6-8
drafts); batch only if the user asks:
- Latest **Seedream** per the registry at **1k**, **4:5 straight out of the model** (`width 1080`,
  `height 1350`; 6-8 shots, one per pose / default shot). While the registry's Seedream 4:5 test is PENDING,
  run ONE image job first as the test, `miraya.py check` it, record the result via the
  `miraya-higgsfield-models` skill; continue only if it is 4:5, otherwise stop and ask the user.
- References on every job: character sheet (@Image 1) + outfit photos + location + pose reference.
Check `balance`, state the draft cost in one line. Run the jobs with `generate_image`, pull with
`miraya.py pull "<Shoot>" image <urls>`, review each file against the Lock Notes and the character sheet
(face, outfit, embroidery, AND jewellery / maang tikka / bangle count / handbag / shoes / hairstyle / no bindi), re-prompt clear failures (one
change per attempt), then show the drafts with a numbered list and your verdict per file. Ask: "Which ones
should go to final?" and **wait**.
Drafts never go to Instagram Ready Shots and never get the logo.

**Reels (prompt only, never generated by Claude):** write the reel prompts in `prompts.md` under
"Reel prompts" (format in `higgsfield-playbook.md`): 9:16, Seedance 2.5 per the registry, 15s main + 8-10s
alt, following `higgsfield-seedance-prompt-writer.md` + `reel-direction.md` + an ACTING TASK from
`higgsfield-acting-director.md`, built on the Reference Study. Give the user each prompt in a code block with
the settings to set and the reference files in attach order (character sheet first). The user generates the
reel themselves in Higgsfield. Do not run, draft, finalize, pull or review video generations.

### Gate 5 - Images: FINAL highest quality / Reels: logo on the user's video
**Images**, only for the drafts the user picked. **FINAL tier** (details in `higgsfield-playbook.md`):
re-render (1 output, lands in Sample Generation as `final-*`; batch only if the user asks) with the latest
**Seedream** at its highest resolution (2k for 5.0 Pro), 4:5 (`width 1080`, `height 1350`), same prompt +
same references, with the picked draft attached as the first reference ("authoritative for composition,
pose, framing and light").
1. Pull finals: `miraya.py pull "<Shoot>" final-image <urls>` (lands in Sample Generation as `final-*`).
2. Review finals against the picked drafts, the character sheet and Lock Notes (face, outfit, embroidery,
   jewellery, shoes, hairstyle must all match).
3. Optional text overlay (only if asked / concept needs a hero word): fonts from `References/Fonts`, colours
   from `colorPallete.md`, safe zones + logo zone clear.
4. `miraya.py promote "<Shoot>" <final image files in carousel order>` -> exact **1080x1350 (4:5) images**,
   Miraya logo stamped bottom centre per `references/logo-spec.md`, spec checks run, logo x / y / width / height printed.
5. Read every promoted image: if the logo covers embroidery / neckline / hem ->
   `miraya.py relogo "<Shoot>" "<file>" --raise N`.

**Reels**: when the user pastes / drops a finished video (a file path, or a file in the shoot's
`VideoGenerations/`), the ONLY job is the logo:
1. `miraya.py add-video "<Shoot>" <video file>` -> copied into `Sample Generation/<Shoot>/VideoGenerations/`
   as `reel-NN` (the clean master, never stamped).
2. `miraya.py promote "<Shoot>" "<Shoot> - reel-NN.mp4"` -> 1080x1920 (9:16) reel in Instagram Ready Shots
   with the logo bottom centre per `references/logo-spec.md`; report the logo x / y / width / height.
   If the video is not 9:16, `promote` refuses: tell the user (never crop it).
3. If the user says the logo covers something, re-promote with `--raise N`.
Do not critique, re-prompt or regenerate the video unless the user asks.
6. Write `caption.md` (per `references/captions.md` and the caption rules in `Performance/insights.md`;
   captions are never placed on the assets themselves): reel caption + image / carousel caption, each with target
   keywords, hashtags, CTA; carousel order + alt text matching the promoted file numbers.
7. Fill Claude's self-score in `generationScore.md` (template), leave "Your score" for the user.
8. Report: file list, carousel order, logo position per file, where the caption is, and ask the user to score.

### Gate 6 - Learn (when the user has scored)
Distil the user's scores and notes into rules in `Generations/_learnings.md` (format in `feedback-loop.md`).
Gate 0 of the next shoot applies them.

---

## Defaults (state them in one line, do not ask)
- Models: from the registry (Soul 2.0 new-model sheets at 16:9, Soul Cinema new locations at 9:16 + 16:9, latest
  Seedream for the 16:9 character sheet, 4:5 image shots and edits; Seedance 2.5 at 9:16 for reel PROMPTS only).
- Batch size: **1** for every image job; more only when the user explicitly asks.
- New model: Soul 2.0 model sheet, 16:9, 3 panels, white half-sleeve tee + blue denim + white sneakers, Sheet
  Grey background. Character sheet (Sample Generation): the outfit from References/Outfits.
- Character sheet: Seedream 2k, 16:9, 3 panels on neutral soft grey.
- Drafts: images latest Seedream 1k, native 4:5.
- Finals: images latest Seedream max resolution, native 4:5, delivered 1080x1350 with logo.
- Reels: Claude writes the prompt; the user generates it; Claude stamps the logo -> 1080x1920.
- In reel prompts: audio off unless a voice / sound is wanted (music is added in the edit).
- Carousel: 5-7 slides; order = hero, detail, movement, portrait, location wide, detail 2, closing look.
- Captions: English with light Hinglish, Siliguri + occasion keywords, 1 CTA (visit B-35 Planet Mall / DM to order).

## Running jobs on Higgsfield
- **Images:** run them directly with the Higgsfield MCP (`generate_image`, upload references with
  `media_upload` first). If no generating tool is available, give the user each job ready to paste (model,
  settings, ratio, reference files in attach order, prompt in a code block); they run it and say "pull". Then
  `show_generations` (type image) -> new items by `created_at` -> `miraya.py pull`.
- **Videos:** never through the MCP. Prompt in a code block + settings + attach order for the user; when they
  paste the finished video, `add-video` + `promote` (logo only).

---

## Script
`scripts/miraya.py` (Python 3 stdlib + `scripts/media.swift`, a native macOS helper compiled automatically
with `swiftc` on first use; no ffmpeg / Pillow needed):
- `scan` - inventory References, flag gaps
- `new-shoot <model> <outfit> <location>` - create the folder tree + templates
- `pull <shoot> <sheet|image|final-image> <url...>` - download Higgsfield image results into Sample Generation
- `add-video <shoot> <file...>` - copy a video the user generated into Sample Generation `VideoGenerations/` as `reel-NN` (then `promote` it for the logo)
- `pull-model <Name> <url...>` - download new-model sheet candidates into `References/Models/<Name>/_candidates/`
- `pick-model <Name> <file...>` - move the picked candidate(s) up into `References/Models/<Name>/`
- `promote <shoot> [--raise N] [--no-logo] <file...>` - copy to Instagram Ready Shots, scale to 1080x1350 / 1080x1920 (refuses wrong ratios, never crops), stamp logo
- `relogo <shoot> <ready-file> --raise N` - re-stamp a 4:5 image from its clean source with the logo moved up
- `logo <in> <out> [--raise N]` - stamp the logo on a file; output must be inside Instagram Ready Shots
- `check <path>` - report size / aspect ratio of every media file under a path
- `scores` - aggregate all generationScore.md files
- `frames <video> [out_dir] [fps]` - extract frames for reviewing a reel / reference video
`--no-logo` only when the user explicitly asks for a logo-free version.
