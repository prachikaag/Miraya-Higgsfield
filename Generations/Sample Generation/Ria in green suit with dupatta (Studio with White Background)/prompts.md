# Ria in green suit with dupatta (Studio with White Background) - production sheet

**Started:** 2026-11-23
**Model:** Ria | **Outfit:** green suit with dupatta | **Location:** Studio with White Background | **Category:** <fill>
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
User request: Ria in References/Outfits/green suit with dupatta, light minimal makeup. Location defaulted to Studio with White Background (sheet itself is on Sheet Grey #D4D4D2).
Job sheet-01: `seedream_v5_pro`, 16:9, 2k, 1 output, job 46ccff8d-0334-4be8-ae5b-b3f5060874fc. Outfit photos rotated upright (sips -r 90) before upload.
Refs (attach order): @Image 1 Ria model-sheet-02 (38619660); @Image 2-10 outfit IMG_9883 (front full), 9884, 9885 (close-up), 9876 (close-up), 9880 (back), 9879 (back), 9878 (side), 9882 (dupatta), 9875.
OUTFIT LOCK (as prompted): olive silk-chanderi angrakha kurta, knee-length A-line, V-neck wrap from her right shoulder to a tie-string at her left waist, full sleeves with flared cuffs; antique rose-gold zari + sequin paisley-peacocks at both sides of the V, vine jaal with lotus + paisley-peacocks down the overlap edge to the hem, vine down each outer sleeve + embroidered cuff band; plain back; olive flared palazzo; sheer olive organza dupatta, scattered sequins, scalloped zari vine border, paisley-peacock corners, tassel latkans, over the left shoulder.
STYLING (proposed, awaiting user OK): antique rose-gold small maang tikka with pearl drop, small jhumkas with pearl drops ~3 cm, no necklace, 2 thin antique gold bangles LEFT wrist only, 1 slim gold ring right hand, olive silk potli with rose-gold zari on the right wrist, antique gold embroidered juttis, hair open straight side parting; LIGHT MINIMAL MAKEUP (dewy skin, nude-pink lip, thin brown kajal, hint of peach blush, no lashes); no bindi; short nude nails.

### Check sheet-01 (Claude)
- Outfit: PASS. Angrakha wrap with side tie, paisley-peacocks at the V, vine jaal down the overlap, embroidered cuffs, plain back, flared palazzo, sheer dupatta with scalloped border, corner paisley and tassels.
- Fabric: MINOR. Reads more matte / crinkled than the soft silk sheen in the photos; kurta flare a little narrower; palazzo hem not ruffled.
- Makeup: PASS. Light and minimal as asked. Maang tikka + jhumkas present, no bindi.
- Layout: MINOR. Chin and lips show at the top of panel 1, hair at the top of panel 2 (head should be fully out of frame).
- Bangles: FAIL. Left wrist in panels 1-2 is right, but in panel 3 about 3 bangles sit on the RIGHT wrist (lock: 2 on left only).
- Hair: MINOR. Past the shoulders in panel 3, a shoulder-length bob in panel 2.
- Potli + juttis: PASS, consistent across panels 1-2.

### Fix 1 - dupatta border + tassels (user, 2026-11-23) -> sheet-02
User: border wrong, each dupatta corner has only ONE tassel; refs IMG_9876, IMG_9882, IMG_9880.
Job f0568a62-6358-4114-a795-8427878b585b: `seedream_v5_pro` is_inpaint, 16:9, 2k, 1 output. Refs: @Image 1 sheet-01 (46ccff8d), @Image 2 IMG_9876 (ea356ab7), @Image 3 IMG_9880 (737055d2), @Image 4 IMG_9882 (bd7ab06d).
DUPATTA LOCK (corrected): one long edge carries a WIDE (~12 cm) band of antique rose-gold zari + sequin leafy vines with small lotus flowers, outer edge a fine scalloped zari vine line; the other edges only the fine scalloped zari vine edging; plain sheer olive organza body with tiny scattered sequins; each corner one paisley-peacock motif + exactly ONE small olive bead tassel. Worn over her RIGHT shoulder (as in the photos): band falls down the front beside the kurta, and crosses the back diagonally.
Check sheet-02: wide embroidered band PASS (front + back), one tassel per corner PASS, rest of the sheet unchanged. Still open from sheet-01: bangles on the right wrist in panel 3, chin/hair at the top of panels 1-2, hair length differs panel 2 vs 3, fabric a little matte.

### Fix 2 - dupatta shoulder-band design (user, 2026-11-23) -> sheet-03
User: replace the shoulder-side border design with References/Outfits/green suit with dupatta/Screenshot 2026-11-23 at 3.54.01 PM.png.
Job a7abbf54-a78c-4cb2-931a-baee2cc80023: `seedream_v5_pro` is_inpaint, 16:9, 2k, 1 output. Refs: @Image 1 sheet-02 (f0568a62), @Image 2 the screenshot (cf38f4bd).
DUPATTA BAND LOCK (from the screenshot): open, airy hand embroidery on sheer olive organza with plain fabric showing between motifs; thin champagne-gold zari stems curling in soft S-curves; small paired bud leaves each filled with a tiny muted rose-gold sequin; scattered small star-shaped lotus flowers and an occasional larger five-petal lotus-leaf motif with fine zari veins; outer edge a single wavy scalloped zari vine with bud leaves (no straight ruled lines, no dense lace look).
Check sheet-03: band now open curling vines with bud leaves + lotus motifs, olive showing through, front + back PASS; one tassel per corner kept PASS; rest unchanged. Still open: bangles on right wrist in panel 3, chin/hair at top of panels 1-2, hair length panel 2 vs 3, fabric slightly matte.

## Reel prompts
### REEL reel-01 - Look up, hair, neckline, sleeve, two twirls, 9:16, 10s (user runs in Higgsfield)
User brief (2026-11-23): starts looking down; zoom in as she looks up and moves the front strands back; show the neckline and suit design; show the arm design; a couple of twirls as it zooms out. 10s.
Model: seedance_2_5 | omni_reference | 9:16 | 10s | audio off
Attach (in order): @Image 1 = CharacterSheet/Ria in green suit with dupatta (Studio with White Background) - sheet-03.png, @Image 2 = ref-neckline-upright.png (IMG_9885 rotated upright, in this shoot folder), @Image 3 = References/Outfits/green suit with dupatta/Screenshot 2026-11-23 at 3.54.01 PM.png
Note: the twirls go beyond the reel-direction rule (max one slow half-turn) because the user asked for them; kept unhurried (1.2s per turn) to protect the embroidery.
Prompt:
```
SCENE CONTEXT
Ria, an Indian woman in her mid-20s, stands alone on her mark in a bright white studio in an olive green angrakha suit with a sheer olive dupatta over her right shoulder. Her friend films her for an outfit post from straight in front of her at chest height, about 3 meters away.

ACTIVE REFERENCES
@Image 1 = character sheet - Ria's face, skin tone, hair and build; the outfit exactly (olive angrakha kurta, flared palazzo, sheer dupatta) and the styling (pearl-drop maang tikka, pearl jhumkas, gold juttis). Sheet background, pose and lighting are not inherited. 100% matches the reference.
@Image 2 = outfit close-up - authoritative for the V-neckline embroidery: the antique rose-gold paisley-peacock motif on each side of the V, the leafy vine with lotus flowers running down the wrap edge, and the embroidered sleeve cuff band.
@Image 3 = dupatta close-up - authoritative for the dupatta's shoulder band: open curling zari vines with sequin bud leaves and small lotus flowers on sheer olive organza.

LOCATION MAP
Seamless white cyclorama studio, the white floor curving up into a white wall with no visible corner. Ria stands centred on her mark in the midground, about 1.5 meters in front of the wall. Camera straight on at her chest height, 3 meters away. Large soft key light from camera-left at 45 degrees, broad fill from camera-right, the white cyc glowing evenly behind her.

FIRST FRAME / BLOCKING
At 0.0s Ria stands full-length and centred, facing the camera, weight on her left hip, arms relaxed at her sides, the dupatta falling over her right shoulder down the front. Her head is bowed and her eyes look down at the floor just in front of her juttis. A full, readable composition from the first frame.

FORMAT MODE
One continuous shot, 10.0s, the camera does not cut on its own.

OPTICS
Smooth optical zoom only, rectilinear, natural perspective: 47 deg FOV full-length at the start, zooming in to 18 deg FOV head-to-chest, then back out to 47 deg FOV full-length.

CAMERA
Mounted on a tripod at her chest height, straight on, the zoom moves at a steady even speed with soft ease-in and ease-out; a gentle tilt down and back up follows the details. Focus stays on her throughout. Soft highlight roll-off, rich natural skin tones.

ACTING TASK - RIA
SCENE DIRECTION, UNSPOKEN: give her friend the one clip for the outfit post.
MOTIVE: this is the suit she picked for her cousin's mehendi and she wants it seen properly.
GOAL: make the embroidery, the sleeves and the flare all read in one take.
OBSTACLE: the front strands of her hair keep falling over the neckline embroidery.
TACTIC: checks that the hem sits right at her feet, then looks up to her friend's face (the lens) for the go-ahead, clears her hair from the neckline, presents each detail to the lens and checks her friend's reaction, then commits to the twirls. Moment-to-moment tasks are given in the timed stages below.
PERFORMANCE CONTINUITY: gaze stays engaged with the current target (the floor, the lens, her own sleeve); natural blinking and breathing continue; living eyes with real catch-lights.

0.0-1.5s - 47 deg FOV, full-length: head bowed, eyes on the floor in front of her juttis, her left fingertips straighten the kurta hem at her thigh. END STATE: still bowed, full-length, centred.
1.5-3.5s - smooth zoom in from 47 deg to 18 deg FOV, ending head to chest: she lifts her head and her eyes find the lens; her left hand rises and her fingertips sweep the front strands of her jet-black hair back behind her left ear; the 2 thin gold bangles on her left wrist slide and settle; the pearl jhumka swings and settles. END STATE: head to chest, hair tucked behind her ear, eyes in the lens, small smile starting.
3.5-4.8s - 18 deg FOV, slow tilt down to the neckline: her left hand lowers away from her body; the V-neckline fills the frame: the rose-gold paisley-peacock on each side of the V and the leafy vine with lotus flowers running down the wrap edge, sharp and catching the light. END STATE: neckline embroidery centred, hands clear of it.
4.8-6.0s - 18 deg FOV, tilt settles on her left arm: she raises her left forearm in front of her waist and slowly turns her wrist, presenting the embroidered sleeve: the vine running down the outer sleeve and the deep embroidered cuff band with a paisley-peacock; her eyes drop to the cuff and back up to the lens. END STATE: cuff embroidery sharp in frame, 2 bangles on the left wrist.
6.0-10.0s - smooth zoom out from 18 deg back to 47 deg FOV, full-length: she lowers her arm and does two unhurried twirls on the spot to her right, each full turn taking 1.2 seconds, arms slightly away from her body; the kurta's panelled flare and the palazzo bell out and swing, the sheer dupatta lifts off her shoulder and floats out behind her; she slows out of the second turn and stops facing the camera. END STATE: full-length, centred, still, facing the lens with a real smile, the dupatta settled over her right shoulder, the hem settled.

PHYSICS
The olive silk-chanderi kurta has medium weight with a soft sheen; the flare swings out on the turns and drops back in 0.8 seconds. The palazzo bells out and settles with the kurta. The sheer organza dupatta is light: it floats wider and slower than the kurta and settles in 1.0 second. Hair swings on the turns and settles in 0.8 seconds. Jhumkas sway and settle; the 2 bangles slide and clink on the left wrist. Soft contact shadow under her juttis on the white floor.

LIGHTING
High-key studio light, 5600K, large soft key from camera-left at 45 degrees, broad fill from camera-right, the white cyc evenly lit, haze 0%. The light keeps the same direction and level for the whole take; the zari embroidery and sequins catch small highlights as she moves.

WARDROBE
Exactly as @Image 1: olive green silk-chanderi angrakha kurta, knee-length A-line with a panelled flare, V-neck wrap from her right shoulder to a thin tie-string at her left waist, full sleeves with slightly flared cuffs; antique rose-gold zari and sequin embroidery: a paisley-peacock on each side of the V, a leafy vine with lotus flowers and paisley-peacocks down the full wrap edge, a vine down each outer sleeve and an embroidered cuff band; plain back. Matching olive flared palazzo. Sheer olive organza dupatta over her right shoulder with tiny scattered sequins; one long edge carries an open band of curling zari vines with sequin bud leaves and small lotus flowers as in @Image 3; each corner has one paisley-peacock motif and exactly one small olive tassel. The embroidery stays sharp and identical through the whole take.
STYLING: small antique gold maang tikka with a single pearl drop on the centre parting; small antique gold jhumkas with pearl drops; no necklace; exactly 2 thin antique gold bangles on her LEFT wrist, right wrist bare; 1 slim gold ring on her right hand; antique gold embroidered juttis. Hair: jet-black, sleek and straight, side parting on her right, face-framing layers at the front, worn open. Light minimal makeup: fresh dewy skin, soft nude-pink lips, a thin line of brown kajal, a hint of peach blush. Clean bare forehead under the maang tikka with no bindi; short nude nails.

STYLE
Photoreal fashion reel, natural skin texture with visible pores, true-to-life olive fabric colour, crisp embroidery, fine grain.

OUTPUT SETTINGS
9:16 vertical, real-time throughout.

POSITIVE LOCKS / HOLD FOR THE FULL TIMELINE
Same face as @Image 1 for the whole take; one woman in frame.
Outfit identical throughout: paisley-peacocks on both sides of the V-neck, vine down the wrap edge, embroidered sleeve cuffs, sheer dupatta with the open vine band and one tassel per corner.
Same jewellery throughout: pearl-drop maang tikka, pearl jhumkas, exactly 2 gold bangles on the left wrist only, gold juttis.
The lower part of the frame (69-76% height) shows calm palazzo, floor or plain white cyc in the full-length moments.
Clean frame with no text, captions or watermark. Vertical 9:16 throughout.
```
Status: [x] prompt given  [ ] user pasted video (reel-NN)  [ ] logo stamped / promoted
