# Higgsfield playbook - models, settings, the MCP loop

## What the connected Higgsfield MCP can do
Tools seen: `list_workspaces`, `workspace_select`, `balance`, `models_list`, `models_get`,
`show_generations`, `import-claude-motion-from-url`. The connector states it **cannot generate media or
upload arbitrary files**. So:
- Claude: takes models from the registry (see below), writes every job,
  checks `balance`, then **pulls finished results** with `show_generations` (returns `id`, `job_set_type`,
  `url`, `created_at`; paginate with `cursor`) and downloads them with the script.
- User: runs the jobs in the Higgsfield app (attach references in the listed order, paste prompt, set ratio).
- If a later connector version exposes generation tools (`generate_image`, `generate_video`, `upload`, presets,
  Soul ID, Elements), use them directly with the same jobs. Always re-check the tool list at the start of a shoot.

## Which model - the registry decides
**Always read `.claude/skills/miraya-higgsfield-models/registry.md` before writing any job.** It is maintained by the
`miraya-higgsfield-models` skill and holds the user's assignments, verified ids, params and the 4:5 route.
Current assignments (check the registry, it wins if this differs):
| Job | model_id | Ratio |
|---|---|---|
| New characters | `soul_2` (Soul 2.0) | 3:4, reference-only |
| Locations from scratch | `soul_cinematic` (Soul Cinema) | 9:16 + 16:9, reference-only |
| Character sheet | latest Seedream (`seedream_v5_pro`) | 16:9 |
| Posted image shots | latest Seedream (`seedream_v5_pro`, `width 1080` / `height 1350`) | 4:5 - **PENDING TEST** |
| Edits / one-detail fixes | latest Seedream (`seedream_v5_pro`, `is_inpaint: true`) | keeps the source size |
| Videos / reels | `seedance_2_5` (Seedance 2.5) | 9:16 |
Never pick a different model on your own. If a job needs something the registry does not cover, or a job
fails on an id / parameter, use the `miraya-higgsfield-models` skill (it verifies with `models_get` and asks the user).

## Ratio rules
- **Videos: always 9:16. Posted images: always 4:5, straight out of the model. Character sheet: 16:9.**
- **Never crop, trim or outpaint** a posted image or reel to change its ratio. `promote` refuses files that are
  not already 4:5 / 9:16 (it only scales them to 1080 wide).
- Seedream 4:5: while the registry says PENDING TEST, the first image draft job of a shoot IS the test
  (registry "Seedream 4:5 test"). Only continue with 4:5 shots once it passes; if it fails, stop and ask the user.

## Quality tiers (gated: drafts first, finals only for what the user picked)
| Asset | DRAFT tier (Gate 4, Sample Generation) | FINAL tier (Gate 5, Instagram Ready Shots) |
|---|---|---|
| New character refs (Gate 1) | `soul_2` 2k, 3:4 (reference-only) | - |
| New location views (Gate 1) | `soul_cinematic` 2k, 9:16 + 16:9 (reference-only) | - |
| Character sheet (Gate 2) | `seedream_v5_pro` 2k, 16:9 | - |
| 4:5 images | latest Seedream, resolution **1k**, `width 1080` / `height 1350` (native 4:5) | latest Seedream, resolution **2k** (its max), `width 1080` / `height 1350`, same prompt + refs, the picked draft attached FIRST as "authoritative for composition, pose, framing and light" |
| 9:16 reels | `seedance_2_5` `omni_reference`, **`draft: true`** (480p), 9:16 | finalize: `seedance_2_5` with **`draft_job_id` = picked draft's job id**, resolution **4k or 1080p - ASK the user each time**, `bitrate_mode: high` (keeps the exact approved take; must be within 7 days of the draft) |
| Fallback if the draft has expired | - | re-run the same prompt at the chosen resolution (4k / 1080p), high bitrate, with the draft's first frame as `start_image` |
Finals are delivered at Instagram's spec by `promote`: 1080x1920 reels, 1080x1350 images (scaled only, never
cropped), with the logo. The masters stay in Sample Generation as `final-*`.
Final reel resolution is the user's choice: before every final reel ask "4k or 1080p?", showing the `balance`
and that 4k costs far more credits (sharper after downscale) while 1080p already matches Instagram's 1080x1920.

## Settings that every job must state
- model: from the registry. Ratio: reels `9:16`; posted images 4:5 (Seedream `width 1080` / `height 1350`);
  character sheet `16:9`; new-character refs 3:4; new-location refs 9:16 + 16:9.
- resolution: per the quality tier above (draft vs final). Never skip the draft tier.
- Reference count within the model's limit (registry): Seedream 5.0 Pro max 10, Soul 2.0 / Soul Cinema max 1,
  Seedance 2.5 max 30 images.
- `generate_audio`: false by default for reels (music is added in the edit); true only for talking / ambient takes.
- Duration: main reel 15s, alt 8-10s; detail b-roll 5s.
- Reference attach order (list it explicitly): 1 character sheet, 2 model face photo, 3 outfit front,
  4 outfit embroidery close-up, 5 location, 6 pose / video reference.

## Job block format (write each job in prompts.md like this)
```
### JOB img-03 - Embroidery detail, 4:5
Model: seedream_v5_pro (latest Seedream) | width 1080, height 1350 (4:5) | resolution 1k (draft) / 2k (final)
Attach (in order): @Image 1 = CharacterSheet/<Shoot> - sheet-01.png, @Image 2 = Outfits/<outfit>/<closeup>.jpg, @Image 3 = Pose reference .../<pose>.jpg
Prompt:
<code block>
Status: [ ] queued  [ ] generated  [ ] reviewed  [ ] promoted
```

## Credits
Check `balance` before a batch and state the planned job count (e.g. "1 sheet + 7 stills + 2 reels with
480p drafts"). Use drafts and 1k test renders for new concepts; spend final resolutions only on approved setups.
Same defect across 3-4 takes = the prompt or the references are the problem, change approach instead of re-rolling.

## Pulling results
1. Note the shoot start time. `show_generations` type `image` and `video`; keep items with `created_at` after it
   and `status: completed`. If unsure which belong to this shoot, show the user a short list (time + model) to confirm.
2. `python3 <skill>/scripts/miraya.py pull "<Shoot>" <kind> <url1> <url2> ...` with kind = `sheet`, `image`,
   `video` (drafts) or `final-image`, `final-video` (finals).
3. Record `id` + model next to the job in prompts.md: the draft id is needed to finalize reels, and scores are
   traced to models.
