# Higgsfield playbook - models, settings, the MCP loop

## Who does what
- **Images (MCP):** Claude takes models from the registry, writes every job, checks `balance`, runs it with
  `generate_image` (references uploaded with `media_upload`), then pulls results with `show_generations`
  (type image; returns `id`, `url`, `created_at`; paginate with `cursor`) and downloads them with the script.
  If no generating tool is available, the user runs the image job in the Higgsfield app and says "pull".
- **Videos (prompt only):** Claude NEVER generates, drafts, finalizes, pulls or upscales a video through the
  MCP. Claude writes the reel prompt + settings + attach order; the user generates it in Higgsfield and
  pastes / drops the video; Claude runs `add-video` + `promote` to stamp the logo. That is all.

## Which model - the registry decides
**Always read `.claude/skills/miraya-higgsfield-models/registry.md` before writing any job.** It is maintained by the
`miraya-higgsfield-models` skill and holds the user's assignments, verified ids, params and the 4:5 route.
Current assignments (check the registry, it wins if this differs):
| Job | model_id | Ratio |
|---|---|---|
| New characters (model sheet) | `soul_2` (Soul 2.0) | 16:9, 3 panels, reference-only |
| Locations from scratch | `soul_cinematic` (Soul Cinema) | 9:16 + 16:9, reference-only |
| Character sheet | latest Seedream (`seedream_v5_pro`) | 16:9 |
| Posted image shots | latest Seedream (`seedream_v5_pro`, `width 1080` / `height 1350`) | 4:5 - **PENDING TEST** |
| Edits / one-detail fixes | latest Seedream (`seedream_v5_pro`, `is_inpaint: true`) | keeps the source size |
| Reel PROMPTS (user generates) | `seedance_2_5` (Seedance 2.5) | 9:16 |
Never pick a different model on your own. If a job needs something the registry does not cover, or a job
fails on an id / parameter, use the `miraya-higgsfield-models` skill (it verifies with `models_get` and asks the user).

## Ratio rules
- **Videos: always 9:16. Posted images: always 4:5, straight out of the model. Character sheet: 16:9.**
- **Never crop, trim or outpaint** a posted image or reel to change its ratio (if a pasted video is not 9:16, tell the user). `promote` refuses files that are
  not already 4:5 / 9:16 (it only scales them to 1080 wide).
- Seedream 4:5: while the registry says PENDING TEST, the first image draft job of a shoot IS the test
  (registry "Seedream 4:5 test"). Only continue with 4:5 shots once it passes; if it fails, stop and ask the user.

## Image quality tiers (gated: drafts first, finals only for what the user picked)
| Asset | DRAFT tier (Gate 4, Sample Generation) | FINAL tier (Gate 5, Instagram Ready Shots) |
|---|---|---|
| New model sheet (Gate 1) | `soul_2` 2k, 16:9, 3 panels (reference-only), white half-sleeve tee + blue denim, 1 output | - |
| New location views (Gate 1) | `soul_cinematic` 2k, 9:16 + 16:9 (reference-only) | - |
| Character sheet (Gate 2) | `seedream_v5_pro` 2k, 16:9 | - |
| 4:5 images | latest Seedream, resolution **1k**, `width 1080` / `height 1350` (native 4:5) | latest Seedream, resolution **2k** (its max), `width 1080` / `height 1350`, same prompt + refs, the picked draft attached FIRST as "authoritative for composition, pose, framing and light" |
Finals are delivered at Instagram's spec by `promote`: 1080x1350 images (scaled only, never cropped), with the
logo. The masters stay in Sample Generation as `final-*`. Reels have no tiers here: the user generates them;
the pasted video is the master (`reel-NN` in Sample Generation) and `promote` delivers it at 1080x1920 with the logo.

## Settings that every image job must state
- model: from the registry. Ratio: posted images 4:5 (Seedream `width 1080` / `height 1350`);
  character sheet `16:9`; new-model sheet 16:9; new-location refs 9:16 + 16:9.
- resolution: per the quality tier above (draft vs final). Never skip the draft tier.
- batch: **1** (count 1) for every image job. Run variations (count 2-4) only when the user explicitly
  asks for a batch in that request.
- Reference count within the model's limit (registry): Seedream 5.0 Pro max 10, Soul 2.0 / Soul Cinema max 1,
  Seedance 2.5 max 30 images.
- Reference attach order (list it explicitly): 1 character sheet, 2 model face photo, 3 outfit front,
  4 outfit embroidery close-up, 5 location, 6 pose reference.

## Reel prompt block (for the user to run; Claude never runs it)
Settings to state: Seedance 2.5 (registry), `omni_reference`, 9:16, duration (main 15s, alt 8-10s, detail
b-roll 5s), audio off unless a voice / ambient sound is wanted (music is added in the edit). Resolution is the
user's choice in the app. Attach order: 1 character sheet, 2 model face photo, 3 outfit front, 4 outfit
embroidery close-up, 5 location, 6 video reference (optional start frame image if one was made).
```
### REEL reel-01 - <concept>, 9:16, 15s (user runs in Higgsfield)
Model: seedance_2_5 | omni_reference | 9:16 | 15s | audio off
Attach (in order): @Image 1 = CharacterSheet/<Shoot> - sheet-01.png, @Image 2 = ..., @Video 1 = VideoReference/...
Prompt:
<code block>
Status: [ ] prompt given  [ ] user pasted video (reel-NN)  [ ] logo stamped / promoted
```

## Job block format (write each job in prompts.md like this)
```
### JOB img-03 - Embroidery detail, 4:5
Model: seedream_v5_pro (latest Seedream) | width 1080, height 1350 (4:5) | resolution 1k (draft) / 2k (final) | count 1
Attach (in order): @Image 1 = CharacterSheet/<Shoot> - sheet-01.png, @Image 2 = Outfits/<outfit>/<closeup>.jpg, @Image 3 = Pose reference .../<pose>.jpg
Prompt:
<code block>
Status: [ ] queued  [ ] generated  [ ] reviewed  [ ] promoted
```

## Credits
Check `balance` before generating images and state the planned job count and outputs (1 output per job
unless the user asked for a batch, e.g. "1 sheet + 7 stills = 8 jobs = 8 outputs"). Reels cost Claude nothing:
they are prompts only. Use drafts and 1k test renders for new concepts; spend final resolutions only on approved setups.
Same defect across 3-4 takes = the prompt or the references are the problem, change approach instead of re-rolling.

## Pulling image results
1. Note the shoot start time. `show_generations` type `image` only (never pull videos); keep items with `created_at` after it
   and `status: completed`. If unsure which belong to this shoot, show the user a short list (time + model) to confirm.
2. `python3 <skill>/scripts/miraya.py pull "<Shoot>" <kind> <url1> <url2> ...` with kind = `sheet`, `image`
   (drafts) or `final-image` (finals).
3. Record `id` + model next to the job in prompts.md so scores are traced to models.

## Pasted videos (logo only)
`python3 <skill>/scripts/miraya.py add-video "<Shoot>" <file>` -> `Sample Generation/<Shoot>/VideoGenerations/<Shoot> - reel-NN.<ext>`,
then `miraya.py promote "<Shoot>" "<Shoot> - reel-NN.<ext>"` -> Instagram Ready Shots, 1080x1920, logo per `logo-spec.md`.
