# Miraya Higgsfield model registry

**Single source of truth** for which Higgsfield model does which job for Miraya. The
`miraya-content-studio` skill reads this file before writing any job; nothing else may name a model.
Maintained by the `miraya-higgsfield-models` skill. Last verified against the live catalog: **2026-11-22**.

## Output format rules (user-set, apply to every job)
| Asset | Ratio | Notes |
|---|---|---|
| Videos / reels | **9:16** | always |
| Posted images (image shots, carousel) | **4:5** | must come out of the model at 4:5. **Never cropped, trimmed or outpainted.** |
| Character sheet | **16:9** | the only 16:9 file; 3 panels (front headless + shoes, back headless + shoes, close-up front with head) |
| New-character reference photos | 3:4 (Soul 2.0's closest) | inputs for `References/Models/` only, never posted, never trimmed |
| New-location reference photos | 9:16 + 16:9 (Soul Cinema) | inputs for `References/Locations/` only, never posted, never trimmed |

## Assignments (user-chosen)
| Job | Model | model_id | Status |
|---|---|---|---|
| New characters | Higgsfield Soul 2.0 | `soul_2` | ACTIVE |
| Locations from scratch | Soul Cinema | `soul_cinematic` | ACTIVE |
| Reference images: character sheet (16:9) | **Seedream, latest version** | `seedream_v5_pro` (5.0 Pro is the latest on Higgsfield) | ACTIVE |
| Reference images: posted image shots (4:5) | **Seedream, latest version** | `seedream_v5_pro` with `width: 1080`, `height: 1350` | **PENDING 4:5 TEST** (see below) |
| Edits (fix one detail, keep the rest) | **Seedream, latest version** | `seedream_v5_pro` with `is_inpaint: true` | ACTIVE |
| Videos / reels | Seedance 2.5 | `seedance_2_5` | ACTIVE |

**"Seedream, latest version" rule (user instruction):** always use the newest Seedream on Higgsfield.
On every audit, if a newer Seedream appears (e.g. 5.5), verify it with `models_get` (refs, ratios,
resolution, edit support), switch all Seedream rows to it, log it, and tell the user. Re-run the 4:5 test if
the new version has no native 4:5.

## Seedream 4:5 test (PENDING)
Seedream 5.0 Pro lists no 4:5 aspect ratio (it has 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3, 21:9). It does have
optional `width` / `height` parameters, but it is unconfirmed whether they set the real output size.
The user chose to test it before deciding.
**Test job** (run once, at the first image draft of the next shoot, or on request):
- `seedream_v5_pro`, `resolution: 1k`, `width: 1080`, `height: 1350`, no `aspect_ratio` (if the tool or app
  requires one, use `3:4`), one simple prompt with the shoot's references.
- If the Higgsfield app has no width / height fields for Seedream, the test cannot run there: tell the user.
- Pull it and run `miraya.py check <file>`.
**Result handling:**
- Output is exactly 4:5 -> set the row to ACTIVE, note "4:5 via width/height" here, log it.
- Output is not 4:5 -> report it to the user and ask how to make 4:5 shots (they ruled out trimming; earlier
  option offered: a native-4:5 model such as Nano Banana Pro, 14 refs). Do not make 4:5 shots until they answer.
| Date | Result | Output size |
|---|---|---|

## Per-model details (verified 2026-11-22)

### soul_2 - Higgsfield Soul 2.0 (new characters)
- Aspect ratios: 1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3 (no 4:5). Use **3:4**.
- Params: `quality` 1.5k | 2k (default 2k); `style_id` (not combinable with image refs); `soul_id`.
- Media: max **1** image ref.
- Miraya use: new model reference set (front portrait, three-quarter, profile, full-length) on Sheet Grey from
  `References/colorPallete.md`, plain fitted neutral clothing, 2k, 3:4. Saved to `References/Models/<name>/`.

### soul_cinematic - Soul Cinema (locations from scratch)
- Aspect ratios: 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3, 21:9 (no 4:5). Use **9:16** and **16:9**.
- Params: `quality` 1.5k | 2k (default 2k); `soul_id`.
- Media: max **1** image ref (mood / style reference only).
- Miraya use: 3-4 views (wide, mid, the spot the model stands on, a detail), empty of people, each in 9:16
  (reel backgrounds) and 16:9 (wide context). 2k. Saved to `References/Locations/<name>/`.

### seedream_v5_pro - Seedream 5.0 Pro (latest Seedream: reference images + edits)
- Aspect ratios: 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3, 21:9 (no 4:5 listed; see test).
- Params: `resolution` 1k | 1.5k | 2k (max 2k); `width`, `height` (optional, effect unconfirmed);
  `is_inpaint` (edit mode); `remove_bg`.
- Media: up to **10** image refs (`image_references`).
- Miraya use:
  - Character sheet: **16:9**, 2k, refs = model photos + outfit photos (max 10: 2 model + up to 8 outfit).
  - Image shots: 4:5 via the test above; draft `1k`, final `2k` (max).
  - Edits: `is_inpaint: true`, the image to fix first, then the reference crop; describe only the change.
    The edit keeps the source image's size, so a 4:5 image stays 4:5.

### seedance_2_5 - Seedance 2.5 (videos)
- Aspect ratios: auto, 21:9, 16:9, 4:3, 1:1, 3:4, **9:16** -> always 9:16.
- Modes: `t2v`, `omni_reference` (image / video / audio refs, start_image, end_image), `video_edit`, `video_extension`.
- Duration 4-30s. `resolution` 480p | 720p | 1080p | 4k. `bitrate_mode` standard | high. `generate_audio` (default true -> set false unless sound is wanted).
- Drafts: `draft: true` (480p). Finals: `draft_job_id` = picked draft id (within 7 days), resolution **4k or 1080p - always ask the user**, `bitrate_mode: high`.
- Media: up to 30 image refs (incl. start / end image), 10 video refs, 10 audio refs.
- Prompts: always via the Seedance Prompt Writer + Acting Director references in miraya-content-studio.

## Watch list (check on every audit)
| Looking for | Action when found |
|---|---|
| Newer Seedream (5.5 or later) | verify, switch all Seedream rows (user rule: latest), log, tell the user |
| Native 4:5 in Seedream | mark the 4:5 row ACTIVE, drop the width/height workaround |
| Seedance newer than 2.5 | report only; the user decides |

## Changelog
| Date | Change | By |
|---|---|---|
| 2026-11-22 | Registry created: Soul 2.0 new characters, Soul Cinema locations, Seedream reference images + edits, Seedance 2.5 videos. | user + Claude |
| 2026-11-22 | User: no 3:4 trimming / outpainting of posted images. Seedream = always the latest version (now 5.0 Pro). Character sheets the only 16:9. New-character refs Soul 2.0 at 3:4 and new locations Soul Cinema at 9:16 + 16:9 (reference-only, never trimmed). 4:5 shots: test Seedream width/height 1080x1350 first. Removed the crop / outpaint route. | user + Claude |
