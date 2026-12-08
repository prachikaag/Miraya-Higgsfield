# Ria in red corset with dupatta (Studio with White Background) - production sheet

**Started:** 2026-11-23
**Model:** Ria | **Outfit:** red corset with dupatta | **Location:** Studio with White Background | **Category:** <fill>
**Learnings applied:**
- 

## Gate log
| Gate | Status | Date | Notes / user decision |
|---|---|---|---|
| 1 Model / Location / Outfit confirmed (existing or new) | [ ] | | |
| 2 Character sheet confirmed | [ ] | | |
| 3 Pose + video references studied, shot list confirmed | [ ] | | |
| 4 Image drafts reviewed, user picked: | [ ] | | |
| 4 Reel prompts given to the user | [ ] | | |
| 5 Image finals promoted (logo + caption) | [ ] | | |
| 5 User's reels added + logo stamped | [ ] | | |
| 6 User scored, learnings updated | [ ] | | |

## Reference inventory (attach order)
| Tag | File | Defines |
|---|---|---|

## Lock Notes
IDENTITY LOCK - 
OUTFIT LOCK - 
STYLING LOCK - (jewellery incl. maang tikka + bangles, handbag, shoes, hairstyle, makeup, nails, "no bindi"; final words match the confirmed sheet)
LOCATION ANCHOR - 

## Character sheet check
- [ ] 3 panels: front headless with shoes + jewellery + handbag / back headless with shoes + jewellery + handbag / close-up front with head
- [ ] neutral soft grey background
- [ ] face / pieces / colours / embroidery placement / fabric texture + drape match
- [ ] jewellery (maang tikka, pieces, bangle count per wrist, metal), handbag, shoes, hairstyle + accessories, makeup, nails match the STYLING LOCK; no bindi

## Reference Study (Gate 3)
| Reference | Physics | Movement | Location | Lighting | Camera angle | Camera movement | Face / gaze | Pacing |
|---|---|---|---|---|---|---|---|---|

**Mapping to this shoot:**

## Shot list
| # | Asset | Ratio | Based on reference | Purpose |
|---|---|---|---|---|

## Reel prompts (Gate 4, the user generates these; Claude never runs video jobs)
<!-- one block per reel, see higgsfield-playbook.md "Reel prompt block" -->

## Image jobs - DRAFT tier (Gate 4)
<!-- one block per job, see higgsfield-playbook.md "Job block format" -->

## Image jobs - FINAL tier (Gate 5)

## Review
| File | Higgsfield id / model | Tier | Verdict | Notes |
|---|---|---|---|---|

## Character sheet run (2026-11-23)
Job sheet-01: `seedream_v5_pro`, 16:9, 2k, 1 output, job 10a58dce. Outfit source: References/Outfits/corset with dupatta/red (4 photos rotated upright before upload; no dupatta in the photos, so none was added).
Refs (attach order): @Image 1 Ria model-sheet-02 (015397da); @Image 2 front (2806ad26), @Image 3 back (d127818a), @Image 4 side (634fe6a7), @Image 5 side (f26318ff).
Styling used (proposed, awaiting user OK): silver kundan maang tikka with teardrop, silver kundan drops ~4 cm, no necklace (high band collar), 2 thin silver bangles LEFT wrist only, 1 silver ring right hand, wine satin potli with silver beads, silver strappy block heels, hair open, no bindi.

### Check sheet-01 (Claude)
- Outfit: PASS. Wine silk sleeveless top with high band collar, pale rose-silver beaded flowers with gunmetal vines at collar, chest and asymmetric scalloped hem; back butis + collar button; side ties; wide sheer georgette palazzo. Palazzo flare slightly less full than the reference.
- Face / hair / maang tikka / earrings / no bindi: PASS.
- Layout: MINOR. Chin and hair ends at the top of panel 1.
- Bangles: FAIL. One on each wrist in panel 1 (lock: 2 on left only); 1 on left in panels 2-3.
- Shoes: FAIL. Flat strappy sandals in panel 1, closed silver block pumps in panel 2.

### Fix sheet-02 (2026-11-23, user request): back view had a zip; the garment has a tie back
Edit: `seedream_v5_pro`, is_inpaint, 16:9, 2k, 1 output, job 3c57b3bf. Refs: sheet-01 job 10a58dce + back photo (d127818a).
Result: zip removed; keyhole with one button at the nape, closed centre-back seam, lace-up cord tied in a bow at the lower back, cord ends with tiny silver mirror-disc drops hanging past the hem, butis kept. Other panels unchanged. Bangles / shoes issue from sheet-01 still open.

### sheet-03 (2026-11-23, user request): Seema's face on sheet-02
Edit: `seedream_v5_pro`, is_inpaint, 16:9, 2k, 1 output, job b613b431. Refs: sheet-02 (job 3c57b3bf), Seema face crop (c909f6bb, panel 3 of References/Models/Seema/image.png), Seema model sheet (2d3b62b9).
Check: face, wavy shoulder-length hair and deep warm brown skin match Seema; outfit, tie back, potli, bangles, ring, sandals unchanged. FAIL: maang tikka and earrings were dropped in panel 3.
Note: the folder is still named "Ria in ..." although this sheet is Seema.

### sheet-04 (2026-11-23, user request): makeup + accessories on Seema
Edit: `seedream_v5_pro`, is_inpaint, 16:9, 2k, 1 output, job ec4db037. Refs: sheet-03 (b613b431) + Seema face crop (c909f6bb).
Asked: light maroon-pink lipstick, black eyeliner + kajal, minimal makeup, 3 silver bangles each wrist, kundan rings, maang tikka, earrings, same sandals.
Check: eyeliner with flick, kajal, maroon-pink lips, maang tikka, rings on both hands: PASS. Earrings came out long chandeliers (~6 cm). Seedream added a small kundan side hair clip (not asked; kept in the reel prompt so it matches the sheet). Bangles roughly 3-4 per wrist (one extra higher on the forearm in panel 1). Shoes still differ (strappy sandals front, pumps back). Face slightly sharper than Seema's reference but reads as her.

## Reference Study - VideoReference/2 People Crop Top and Skirt/ScreenRecording_11-23-2026 14-18-56_1.mov (14.4s, screen recording with Instagram UI)
- 0-3s: MS, arms raised with wrists crossed above the head, slow hip sway, eyes from shoulder to lens. 3-6s: full-length, arms up, quarter turn. 6-10s: back to camera, one hand in the hair, one on the hip, look over the shoulder. 10-14s: front full-length, hand on hip, gaze down, to the side, to the lens.
- Light: soft window daylight ~5000K from camera-left, plain warm-grey backdrop. Camera: phone at chest height, static, hard cuts.
- Mapping: kept poses + timing + light; dropped the reference dupatta beat (the red outfit has no dupatta); the back shot shows the tie back.

## Reel prompts
### REEL reel-01 - Seema, arms-up + tie-back reveal, 9:16, 14s (user runs in Higgsfield)
Model: seedance_2_5 | omni_reference | 9:16 | 14s | audio off
Attach (in order): @Image 1 = CharacterSheet/... - sheet-04.png, @Video 1 = References/VideoReference/2 People Crop Top and Skirt/ScreenRecording_11-23-2026 14-18-56_1.mov
Prompt:
```
SCENE CONTEXT
Seema, an Indian woman in her mid-20s, poses alone in front of a plain warm-grey studio backdrop in the wine beaded co-ord with wide georgette palazzo, on a soft daylight afternoon. Her friend films her on a phone from straight in front of her at chest height, about 3 meters away.

ACTIVE REFERENCES
@Image 1 = character sheet - Seema's face, wavy shoulder-length hair, skin tone and build; her makeup (light maroon-pink lipstick, thin black eyeliner with a short flick, black kajal); the outfit exactly (wine silk sleeveless top with a high band collar, pale rose-silver beaded flowers with gunmetal vines at the collar, the centre chest and the asymmetric scalloped hem, back with a keyhole button, beaded flower butis and a lace-up tie with a bow and tiny silver disc drops, floor-length wide sheer wine georgette palazzo) and the styling (silver kundan maang tikka, small silver kundan side hair clip, long silver kundan chandelier earrings, 3 thin silver bangles on each wrist, 2 silver kundan rings, silver strappy block heels). Sheet background, pose and lighting are not inherited. 100% matches the reference.
@Video 1 = motion reference - authoritative ONLY for the pose sequence and its timing: arms raised with wrists crossed above the head, the slow hip sway, the turn to the back with one hand at the hair and one on the hip, the look over the shoulder, the hand-on-hip front pose; also the camera height and the soft daylight. Its person, outfit, jewellery, dupatta, set and every on-screen icon and text are not inherited.

LOCATION MAP
Foreground: pale grey studio floor. Midground: Seema on her mark, 1.5 meters in front of the backdrop. Background: a seamless warm-grey paper backdrop filling the frame. Camera at chest height, straight on. Light from a large window just out of frame camera-left.

FIRST FRAME / BLOCKING
At 0.0s Seema stands facing camera in a medium shot, both arms raised above her head, wrists crossed and hands relaxed, the bangles stacked at her wrists catching the light, chin tipped down, eyes lowered toward her left shoulder. A full, readable composition from the first frame.

FORMAT MODE
Timed multishot, 14.0s, cuts only at the specified points, the camera does not cut on its own.

OPTICS
FOV per segment as stated, rectilinear, natural perspective, no drift mid-segment.

CAMERA
A friend holding a phone steady at chest height with a gentle natural 1 cm sway, otherwise locked; soft highlight roll-off, rich natural skin tones.

ACTING TASK - SEEMA
SCENE DIRECTION, UNSPOKEN: give her friend a clip that shows the whole outfit, front and back, before they head out.
MOTIVE: she picked this co-ord for the tie back and wants it seen.
GOAL: land the over-the-shoulder look at the moment the tie back is fully in frame.
OBSTACLE: the wide palazzo keeps swinging and hiding the line of the back, so she has to slow down and wait for it to settle.
TACTIC: moves to an inner beat, checks her friend's face (the lens) at the end of each pose, waits for the palazzo to settle before she commits to the look back. Moment-to-moment tasks are given in the timed stages below.
PERFORMANCE CONTINUITY: gaze stays engaged with the current target (her own shoulder, the lens, the floor ahead); natural blinking and breathing continue; living eyes with real catch-lights from the window.

0.0-3.0s - SHOT 1 - MEDIUM SHOT, 29 deg FOV, head to hips: arms raised with wrists crossed above her head, she sways her hips slowly to her right and back at 1 km/h, her eyes travel from her left shoulder up to the lens and hold. END STATE: arms up, wrists crossed, eyes in the lens, bangles and rings sharp, the beaded front fully visible.
3.0s HARD CUT
3.0-6.0s - SHOT 2 - FULL-LENGTH, 47 deg FOV: arms still raised, she turns her body a quarter to her left on the spot, the wide palazzo swings and settles, her chin dips and her eyes lower toward the floor ahead. END STATE: three-quarter to camera, arms raised, palazzo settled.
6.0s HARD CUT
6.0-10.0s - SHOT 3 - MEDIUM SHOT, 29 deg FOV, head to mid-thigh: back to camera, her right hand rests in her hair at the back of her head, her left hand on her left hip; she waits for the palazzo to settle, then turns her head over her left shoulder, her wavy hair sliding across her shoulder, and finds the lens. The keyhole button, the beaded butis and the lace-up bow with its silver disc drops sit sharp in the centre of the frame. END STATE: back to camera, head turned over the left shoulder, eyes in the lens.
10.0s HARD CUT
10.0-14.0s - SHOT 4 - FULL-LENGTH, 47 deg FOV, centred: facing camera, her right hand on her waist, left arm relaxed at her side, weight on her right hip; her gaze drops to the floor, moves slowly to the window camera-left, then comes back to the lens and holds. END STATE: centred full-length, hand on waist, still, eyes in the lens, calm backdrop in the upper third.

PHYSICS
The structured silk top holds its shape; the beads glint and shift only with her breathing. The sheer georgette palazzo is light and floaty, it swings wide with each turn and settles in 1.0s in deep soft folds. The silver disc drops on the tie swing and settle. Wavy shoulder-length hair moves with each head turn and settles in 0.8s. The earrings sway and settle; the 3 bangles on each wrist slide and clink. Soft contact shadows under her sandals.

LIGHTING
Soft daylight from a large window camera-left, 5000K, a broad diffused key at 45 degrees to her, gentle fill from the backdrop, soft shadows falling camera-right, haze 0%. The same window light keeps its direction across every cut.

COLOR GRADE
Clean true colour: the deep wine silk and georgette keep their true maroon-burgundy, the pale rose-silver beadwork and silver jewellery catch the window light, warm-grey backdrop as a calm frame; natural deep warm brown skin.

WARDROBE
Exactly as @Image 1: sleeveless wine raw-silk top with a high band collar, pale rose-silver beaded flowers with gunmetal and bronze bead vines around the collar, at the centre chest and along the asymmetric scalloped hem that dips to a point at centre front; back with a keyhole and one button at the nape, small scattered beaded flower butis and a lace-up cord tied in a bow at the lower back with tiny silver disc drops; floor-length very wide sheer wine georgette palazzo. The beadwork stays sharp and identical in every shot.
STYLING: silver kundan maang tikka with a teardrop on her side parting; a small silver kundan hair clip on the side of her head opposite the parting; long silver kundan chandelier drop earrings about 6 cm; no necklace; exactly 3 thin polished silver bangles on EACH wrist; 1 silver kundan ring on the right ring finger and 1 on the left middle finger; silver strappy block-heel sandals. Hair: dark brown-black, shoulder-length soft waves, side parting, worn open. Makeup: light maroon-pink matte lipstick, thin black eyeliner with a short flick, black kajal, light blush, natural skin. Clean bare forehead with no bindi. Jewellery keeps its shape, count, metal and position in every shot.

STYLE
Photoreal fashion reel shot on a phone by a friend, natural skin texture with visible pores, true-to-life fabric colour, fine grain.

OUTPUT SETTINGS
9:16 vertical, real-time throughout.

POSITIVE LOCKS / HOLD FOR THE FULL TIMELINE
Same face as @Image 1 in every shot; one woman in frame.
Outfit identical in every shot: the band collar with beaded flowers, the scalloped beaded hem, the lace-up tie back with silver disc drops, the wide palazzo.
Same jewellery and makeup in every shot: maang tikka, side hair clip, chandelier earrings, 3 silver bangles on each wrist, 2 rings, maroon-pink lips, black eyeliner.
The lower part of the frame (69-76% height) shows calm palazzo, floor or backdrop.
Clean frame with no text, icons, status bar, captions or watermark. Vertical 9:16 throughout.
```
Status: [x] prompt given  [ ] user pasted video (reel-NN)  [ ] logo stamped / promoted

### sheet-05 (2026-11-23, user request): one maang tikka, centre parting
Edit: `seedream_v5_pro`, is_inpaint, 16:9, 2k, 1 output, job 3a713174. Refs: sheet-04 (ec4db037) + Seema face crop (c909f6bb).
Check: side hair clip removed, exactly one maang tikka hanging at the centre of the forehead, centre parting, hair falls evenly to both sides (now smoother, softly bent ends): PASS. Makeup, earrings, bangles, rings, outfit unchanged. Shoes still differ front/back.
Reel reel-01 prompt updated: attach sheet-05 as @Image 1; centre parting, one maang tikka, no side clip.

### REEL reel-01 (v2) - prompt as updated
```
SCENE CONTEXT
Seema, an Indian woman in her mid-20s, poses alone in front of a plain warm-grey studio backdrop in the wine beaded co-ord with wide georgette palazzo, on a soft daylight afternoon. Her friend films her on a phone from straight in front of her at chest height, about 3 meters away.

ACTIVE REFERENCES
@Image 1 = character sheet - Seema's face, shoulder-length hair with a clean centre parting, skin tone and build; her makeup (light maroon-pink lipstick, thin black eyeliner with a short flick, black kajal); the outfit exactly (wine silk sleeveless top with a high band collar, pale rose-silver beaded flowers with gunmetal vines at the collar, the centre chest and the asymmetric scalloped hem, back with a keyhole button, beaded flower butis and a lace-up tie with a bow and tiny silver disc drops, floor-length wide sheer wine georgette palazzo) and the styling (one silver kundan maang tikka on her centre parting, long silver kundan chandelier earrings, 3 thin silver bangles on each wrist, 2 silver kundan rings, silver strappy block heels). Sheet background, pose and lighting are not inherited. 100% matches the reference.
@Video 1 = motion reference - authoritative ONLY for the pose sequence and its timing: arms raised with wrists crossed above the head, the slow hip sway, the turn to the back with one hand at the hair and one on the hip, the look over the shoulder, the hand-on-hip front pose; also the camera height and the soft daylight. Its person, outfit, jewellery, dupatta, set and every on-screen icon and text are not inherited.

LOCATION MAP
Foreground: pale grey studio floor. Midground: Seema on her mark, 1.5 meters in front of the backdrop. Background: a seamless warm-grey paper backdrop filling the frame. Camera at chest height, straight on. Light from a large window just out of frame camera-left.

FIRST FRAME / BLOCKING
At 0.0s Seema stands facing camera in a medium shot, both arms raised above her head, wrists crossed and hands relaxed, the bangles stacked at her wrists catching the light, chin tipped down, eyes lowered toward her left shoulder. A full, readable composition from the first frame.

FORMAT MODE
Timed multishot, 14.0s, cuts only at the specified points, the camera does not cut on its own.

OPTICS
FOV per segment as stated, rectilinear, natural perspective, no drift mid-segment.

CAMERA
A friend holding a phone steady at chest height with a gentle natural 1 cm sway, otherwise locked; soft highlight roll-off, rich natural skin tones.

ACTING TASK - SEEMA
SCENE DIRECTION, UNSPOKEN: give her friend a clip that shows the whole outfit, front and back, before they head out.
MOTIVE: she picked this co-ord for the tie back and wants it seen.
GOAL: land the over-the-shoulder look at the moment the tie back is fully in frame.
OBSTACLE: the wide palazzo keeps swinging and hiding the line of the back, so she has to slow down and wait for it to settle.
TACTIC: moves to an inner beat, checks her friend's face (the lens) at the end of each pose, waits for the palazzo to settle before she commits to the look back. Moment-to-moment tasks are given in the timed stages below.
PERFORMANCE CONTINUITY: gaze stays engaged with the current target (her own shoulder, the lens, the floor ahead); natural blinking and breathing continue; living eyes with real catch-lights from the window.

0.0-3.0s - SHOT 1 - MEDIUM SHOT, 29 deg FOV, head to hips: arms raised with wrists crossed above her head, she sways her hips slowly to her right and back at 1 km/h, her eyes travel from her left shoulder up to the lens and hold. END STATE: arms up, wrists crossed, eyes in the lens, bangles and rings sharp, the beaded front fully visible.
3.0s HARD CUT
3.0-6.0s - SHOT 2 - FULL-LENGTH, 47 deg FOV: arms still raised, she turns her body a quarter to her left on the spot, the wide palazzo swings and settles, her chin dips and her eyes lower toward the floor ahead. END STATE: three-quarter to camera, arms raised, palazzo settled.
6.0s HARD CUT
6.0-10.0s - SHOT 3 - MEDIUM SHOT, 29 deg FOV, head to mid-thigh: back to camera, her right hand rests in her hair at the back of her head, her left hand on her left hip; she waits for the palazzo to settle, then turns her head over her left shoulder, her hair sliding across her shoulder, and finds the lens. The keyhole button, the beaded butis and the lace-up bow with its silver disc drops sit sharp in the centre of the frame. END STATE: back to camera, head turned over the left shoulder, eyes in the lens.
10.0s HARD CUT
10.0-14.0s - SHOT 4 - FULL-LENGTH, 47 deg FOV, centred: facing camera, her right hand on her waist, left arm relaxed at her side, weight on her right hip; her gaze drops to the floor, moves slowly to the window camera-left, then comes back to the lens and holds. END STATE: centred full-length, hand on waist, still, eyes in the lens, calm backdrop in the upper third.

PHYSICS
The structured silk top holds its shape; the beads glint and shift only with her breathing. The sheer georgette palazzo is light and floaty, it swings wide with each turn and settles in 1.0s in deep soft folds. The silver disc drops on the tie swing and settle. Shoulder-length hair moves with each head turn and settles in 0.8s. The earrings sway and settle; the 3 bangles on each wrist slide and clink. Soft contact shadows under her sandals.

LIGHTING
Soft daylight from a large window camera-left, 5000K, a broad diffused key at 45 degrees to her, gentle fill from the backdrop, soft shadows falling camera-right, haze 0%. The same window light keeps its direction across every cut.

COLOR GRADE
Clean true colour: the deep wine silk and georgette keep their true maroon-burgundy, the pale rose-silver beadwork and silver jewellery catch the window light, warm-grey backdrop as a calm frame; natural deep warm brown skin.

WARDROBE
Exactly as @Image 1: sleeveless wine raw-silk top with a high band collar, pale rose-silver beaded flowers with gunmetal and bronze bead vines around the collar, at the centre chest and along the asymmetric scalloped hem that dips to a point at centre front; back with a keyhole and one button at the nape, small scattered beaded flower butis and a lace-up cord tied in a bow at the lower back with tiny silver disc drops; floor-length very wide sheer wine georgette palazzo. The beadwork stays sharp and identical in every shot.
STYLING: exactly ONE small silver kundan maang tikka on her centre parting, the teardrop at the centre of her forehead; long silver kundan chandelier drop earrings about 6 cm; no necklace; exactly 3 thin polished silver bangles on EACH wrist; 1 silver kundan ring on the right ring finger and 1 on the left middle finger; silver strappy block-heel sandals. Hair: dark brown-black, shoulder-length, smooth with softly bent ends, clean centre parting, falling evenly to both sides, worn open. Makeup: light maroon-pink matte lipstick, thin black eyeliner with a short flick, black kajal, light blush, natural skin. Clean bare forehead with no bindi. Jewellery keeps its shape, count, metal and position in every shot.

STYLE
Photoreal fashion reel shot on a phone by a friend, natural skin texture with visible pores, true-to-life fabric colour, fine grain.

OUTPUT SETTINGS
9:16 vertical, real-time throughout.

POSITIVE LOCKS / HOLD FOR THE FULL TIMELINE
Same face as @Image 1 in every shot; one woman in frame.
Outfit identical in every shot: the band collar with beaded flowers, the scalloped beaded hem, the lace-up tie back with silver disc drops, the wide palazzo.
Same jewellery and makeup in every shot: one maang tikka on the centre parting, chandelier earrings, 3 silver bangles on each wrist, 2 rings, maroon-pink lips, black eyeliner.
The lower part of the frame (69-76% height) shows calm palazzo, floor or backdrop.
Clean frame with no text, icons, status bar, captions or watermark. Vertical 9:16 throughout.
```

### sheet-06 (2026-11-23, user request): outfit colour fix
Edit job 74fc2755 on sheet-05 + outfit photos. Measured: reference silk #70262D / palazzo #56151C; sheet-05 #613443 (purple-plum); sheet-06 #7E353F (warm wine red): PASS. FAIL: panel 3 head reverted (maang tikka, earrings, eyeliner gone; parting not centred).
### sheet-07: head restore on sheet-06
Edit job 04ad314e with sheet-05 as head ref. Maang tikka (one), chandelier earrings, eyeliner back. FAIL: hair became long and straight with an off-centre parting; fabric drifted back toward plum (#6E3745).
