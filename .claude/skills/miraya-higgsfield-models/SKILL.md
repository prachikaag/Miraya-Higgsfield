---
name: miraya-higgsfield-models
description: >
  Maintains Miraya's Higgsfield MODEL REGISTRY (registry.md): which Higgsfield model is used for new
  characters, locations, reference images, edits and videos, with verified model ids and parameters
  (videos always 9:16, posted images always native 4:5, character sheets 16:9). Use when the user says "use <model> for <job>",
  "change / update / swap the model", "which Higgsfield model do we use for...", "check / audit the models",
  "is Seedream 5.5 out yet", "new Higgsfield model", or when miraya-content-studio needs to pick a model or a
  job fails because a model id or parameter changed.
---

# Miraya Higgsfield Models

`registry.md` (next to this file) is the only place that decides which Higgsfield model does which job.
`miraya-content-studio` reads it before writing any job. Keep it correct, verified and small.

## Fixed rules (only the user can change these)
- Videos / reels: **9:16**. Posted images: **4:5, straight out of the model**. Never crop, trim or outpaint a
  posted image to reach 4:5. Character sheets and new-model sheets: **16:9**. Reference-only inputs (new
  characters, new locations) use the model's own ratios listed in the registry and are never trimmed.
- If an assigned model cannot produce a required ratio natively, do not invent a workaround: record it in the
  registry and ask the user (as with the pending Seedream 4:5 test).
- Model assignments are the user's decision. Claude may **propose** changes; it swaps only after a clear yes.
  Exception (user instruction): the **Seedream** rows always follow the latest Seedream on Higgsfield; switch
  automatically after verifying it, then tell the user.
- Batch size 1: every image job runs as a single output; variations only when the user explicitly
  asks for a batch. New-character model sheet: Soul 2.0, 16:9, 3 panels, white half-sleeve tee + blue denim.
- Never write a model id into the registry that `models_get` has not confirmed.

## Tools
Higgsfield MCP: `models_list` (type image / video / audio / 3d, paginate with `after`), `models_get`
(full params, media roles + max refs, aspect ratios, durations), `balance`. These only read the catalog.

## Task A - User changes an assignment ("use X for Y")
1. Find the model: `models_list` for the type (all pages) and match the name the user gave. Then
   `models_get <id>`.
2. If the exact model is not in the catalog: say so, show the closest available ids (name, version, ref
   limit, ratios) and either keep the current model or set a **stand-in** that the user agrees to, marked
   STAND-IN in the table and added to the Watch list.
3. Check against the fixed rules: 9:16 for video prompts; native 4:5 for posted image jobs (if missing, tell the
   user, never plan a crop / outpaint); 16:9 for the character sheet;
   max reference images vs what the job needs (e.g. character sheet needs model + outfit photos); resolution
   options for the draft and final tiers; edit / inpaint support for edit jobs; for video models, only what the
   reel PROMPTS need (9:16, ref limits, modes): videos are prompt-only, the user generates them.
4. Update `registry.md`: Assignments row, the per-model details block (from `models_get`, not memory),
   Watch list if needed, a Changelog line (date, what, why).
5. Tell the user what changed in 3-5 lines, including any limitation it introduces (e.g. "only 1 ref image").

## Task B - Audit ("check the models", or more than 30 days since "Last verified")
1. `models_get` every model in Assignments. Compare ids, aspect ratios, params, ref limits, resolutions.
2. `models_list` image + video (all pages) and scan for Watch list items (newer Seedream, native 4:5) and
   newer versions of the assigned families. A newer Seedream is switched in automatically (latest rule).
   If the Seedream 4:5 test is still PENDING, remind the user.
3. Report a short table: model | still valid? | what changed | proposed action. Apply factual fixes (a
   renamed parameter, a new ratio) directly; propose model swaps and wait for a yes.
4. Update "Last verified" and the Changelog.

## Task C - Answer "which model for...?"
Read `registry.md` and answer from it (model, settings, ratio route). If the job has no row, propose one
(Task A step 3 checks) and ask before adding it.

## Task E - Run / record the Seedream 4:5 test
Follow "Seedream 4:5 test" in `registry.md`: give the user the test job, pull the result, `miraya.py check`
it, fill the result table, set the row status, log it. If it is not 4:5, ask the user how to proceed.

## Task D - A Higgsfield job failed (bad id / param / ratio)
Run `models_get` on the model, fix the registry details, record it in the Changelog, and give
miraya-content-studio the corrected job settings.

## After any change
If miraya-content-studio was packaged as a `.skill` file, rebuild both packages:
```
cd "<project>/.claude/skills" && zip -qr ~/Downloads/Miraya-Content-Studio.skill miraya-content-studio -x "*.DS_Store" "*/.bin/*"
zip -qr ~/Downloads/Miraya-Higgsfield-Models.skill miraya-higgsfield-models -x "*.DS_Store"
```
