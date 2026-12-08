# Seema in pink suit green dupatta (Studio with White Background) - production sheet

**Started:** 2026-11-23
**Model:** Seema | **Outfit:** pink suit green dupatta | **Location:** Studio with White Background | **Category:** <fill>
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
User request: Seema in References/Outfits/pink suit green dupatta, keep the kurta, pant and dupatta motifs exactly as in the references. Location defaulted to Studio with White Background (sheet on Sheet Grey #D4D4D2).
Job sheet-01: `seedream_v5_pro`, 16:9, 2k, 1 output, job 143aeb91-a78c-4c2a-839f-f80dbebbe317. Outfit photos rotated upright before upload.
Refs (attach order): @Image 1 Seema model sheet References/Models/Seema/image.png (38f7c159); @Image 2-10 outfit BA230B0E front (a06b5ae8), IMG_9874 front + dupatta (d041e3d1), 9868 yoke close-up (ef93ad31), 9870 cuff close-up (00035938), 9907 pant hem (a9833fb0), 9871 pant hem (608e1415), 9866 back (f49bcabd), 9872 front + dupatta (652968bb), 9869 cuff on arm (30dd289f).
OUTFIT LOCK (as prompted): fuchsia silk-organza straight A-line kurta below the knee, round neck with centre notch, full sheer sleeves; antique gold zari/dabka/sequin yoke: scalloped neckline border, square lattice motifs beside the slit, paisleys + floral sprays with navy thread flowers on both shoulders, centre oval medallion (looped zari ring around a navy/red/gold lotus spray, flanked by two paisleys, navy-gold flower at the bottom point); scattered gold sequin butis; 12 cm cuff bands (gold zari on dusky pink, scalloped edges, sequin line, diamond lattice with navy and red five-petal flowers); plain back. Fuchsia straight cigarette pants, lower 30 cm in zari + sequins: scalloped hem border, arched panels with a large sequin paisley and a tall flowering stem, thin vertical vines, horizontal floral vine on top. Emerald / bottle-green silk-organza dupatta, fine scalloped gold zari edge, tiny gold butis, a pink tassel at each corner, over her right shoulder.
STYLING (proposed, awaiting user OK): antique gold kundan maang tikka with an emerald-green drop, antique gold jhumkas with emerald drops ~4 cm, no necklace, 2 thin antique gold bangles on EACH wrist, 1 slim gold ring right hand, emerald-green silk potli with gold zari on the left wrist, antique gold embroidered juttis, hair open soft waves centre parting, soft minimal makeup (rose lips, thin kajal, light blush), no bindi, short nude nails.

### Check sheet-01 (Claude)
- Kurta yoke + medallion: PASS. Notch neckline, square motifs, shoulder paisleys with navy flowers, centre medallion with the navy/red lotus, flanking paisleys and the navy-gold flower at the point.
- Cuffs: PASS on design (diamond lattice, navy + red flowers, sequin line). FAIL on placement: sleeves end mid-forearm (3/4 length); in the photos they are full length with the cuff at the wrist.
- Pants: PASS. Scalloped hem border, sequin paisley with a tall flowering stem in arched panels, vines.
- Dupatta: PASS. Emerald organza, scalloped gold edge, pink tassels at the corners, over the right shoulder.
- Fabric: PASS. Sheer fuchsia organza with sheen.
- Face / hair: MINOR-FAIL. Face reads lighter-skinned and slimmer than Seema's model sheet; hair longer than her shoulder-length waves.
- Layout: MINOR. Chin and hair show at the top of panels 1-2.
- Styling: PASS. Emerald-drop maang tikka + jhumkas, bangles on both wrists, emerald zari potli on the left wrist, gold juttis, no bindi.

### Fix 1 - remove body butis (user, 2026-11-23): butis only on the sleeves, body plain, as IMG_9872
OUTFIT LOCK update: the kurta BODY (front below the yoke/medallion, sides, whole back) is plain fuchsia organza with NO motifs; small gold sequin flower butis appear ONLY on the sleeves.
- sheet-02, job 6fb5a0f7-33b5-402c-9dd1-05051985b9e0 (inpaint on sheet-01 + IMG_9872 652968bb): back panel and close-up body now clean; panel 1 front still has 3 butis on the camera-right side of the body. PARTIAL.
- sheet-03, job b64610c0-b402-4833-acca-8b9b3b5701a1 (targeted inpaint on sheet-02): the 3 butis are still there; no change. FAIL.
Two edits missed the same spot: change approach (regenerate the sheet with the body-plain lock + full-length sleeves, or retouch the 3 dots by hand) instead of re-rolling the same edit.
User (2026-11-23): leave it. Current sheet = sheet-02 (3 small butis remain on the panel 1 front; later prompts still state the kurta body is plain, butis only on the sleeves). sheet-03 adds nothing over sheet-02.

## Reel prompts
### REEL reel-01 - Dupatta lift, yoke, cuff, half-turn in the white studio, 9:16, 10s (user runs in Higgsfield)
User (2026-11-23): replace the short prompt; add the studio location, the model, and frame-by-frame movement and flow.
Model: seedance_2_5 | omni_reference | 9:16 | 10s | audio off
Attach (in order): @Image 1 = CharacterSheet/Seema in pink suit green dupatta (Studio with White Background) - sheet-02.png, @Image 2 = References/Outfits/pink suit green dupatta/IMG_9872 Background Removed.png, @Image 3 = ref-neckline-upright.png, @Image 4 = ref-pant-hem-upright.png (both in this shoot folder)
Prompt:
```
SCENE CONTEXT
Seema, an Indian woman in her mid-20s, is alone on set in a bright white photo studio in the afternoon, in a fuchsia organza suit with a sheer emerald dupatta. Her friend films her for an outfit post from straight in front of her at chest height, about 3 meters away.

ACTIVE REFERENCES
@Image 1 = character sheet - Seema's face, warm deep-brown skin, brown eyes, dark brown-black shoulder-length wavy hair with a centre parting, slim medium build; the outfit and styling exactly as shown. Sheet background, pose and lighting are not inherited. 100% matches the reference.
@Image 2 = outfit front - the kurta body is plain fuchsia organza; small gold sequin flower butis sit only on the sleeves; the dupatta drape over her right shoulder.
@Image 3 = neckline close-up - authoritative for the gold zari yoke and the centre medallion with the navy, red and gold lotus.
@Image 4 = pant hem close-up - authoritative for the gold zari paisley panels on the pant hems.

LOCATION MAP
A seamless Studio White cyclorama (#F4F4F2): the white floor curves up into the white wall with no visible corner. Midground: Seema on her mark, centred, 2 meters in front of the wall. Camera-right, 1.5 meters behind her: a low rectangular Off-white (#FAF8F2) plaster block, knee height, with soft rounded edges, the only prop. Background: clean glowing white wall. Camera straight on at her chest height, 3 meters away. Light: a large soft key from camera-left at 45 degrees, a white bounce camera-right, a soft rim from behind camera-right that outlines her hair and the organza edges.

FIRST FRAME / BLOCKING
At 0.0s Seema stands full-length and centred, facing the camera, weight on her right leg, left knee softly bent. The emerald dupatta lies over her right shoulder, the front end falling to her knee. Her right hand holds the dupatta edge at her collarbone, her left arm hangs relaxed with the emerald potli on her wrist. Her eyes look down to her right at the floor. A full, readable composition from the first frame.

FORMAT MODE
One continuous shot, 10.0s, the camera does not cut on its own.

OPTICS
Rectilinear, natural perspective. 47 deg FOV full-length, smooth push to 18 deg FOV head to waist, back to 47 deg FOV full-length. No drift outside the stated moves.

CAMERA
Tripod at chest height, straight on. Zoom and gentle tilt move at a steady even speed with soft ease-in and ease-out; focus stays on her throughout. Soft highlight roll-off, rich natural skin tones.

ACTING TASK - SEEMA
SCENE DIRECTION, UNSPOKEN: give her friend the one clip for the outfit post.
MOTIVE: she chose this suit for her cousin's engagement and wants the handwork seen properly.
GOAL: make the dupatta, the neckline and the cuffs all read in one take.
OBSTACLE: the light organza dupatta keeps sliding off her shoulder.
TACTIC: settles the dupatta first, then checks her friend's face (the lens) for the go-ahead before presenting each detail, and commits to the turn once the dupatta stays. Moment-to-moment tasks are given in the timed stages below.
PERFORMANCE CONTINUITY: gaze stays engaged with the current target (the floor, the lens, her own cuff); natural blinking and breathing continue; living eyes with real catch-lights.

0.0-1.5s - FRAME 1 - FULL-LENGTH, 47 deg FOV, locked: eyes down to her right; her right hand lifts the dupatta 20 cm off her shoulder and lets go; the sheer emerald organza floats up, opens like a sail and drifts back onto her shoulder, the front end swinging once and settling at her knee; her eyes lift and find the lens as it lands. END STATE: dupatta settled over the right shoulder, eyes in the lens, full-length centred.
1.5-3.5s - FRAME 2 - smooth push-in from 47 deg to 18 deg FOV, ending head to waist: she draws a slow breath and lifts her chin 5 degrees; her right fingertips move from the dupatta to the neckline and trace down the gold zari yoke from the notch to the top of the medallion, keeping clear of the medallion itself; the emerald-drop maang tikka and jhumkas catch the key light. END STATE: head to waist, hand resting beside the medallion, small smile, eyes in the lens.
3.5-5.0s - FRAME 3 - 18 deg FOV, gentle tilt down 10 degrees: her hand lowers away to her side and the full centre medallion is clear: the looped zari ring around the navy, red and gold lotus, the two flanking paisleys, the navy flower at the point, sharp and glinting. Her shoulders stay still; only her breathing moves the organza. END STATE: medallion centred and unobstructed.
5.0-6.5s - FRAME 4 - 18 deg FOV, tilt settles on her right arm: she raises her right forearm in front of her waist and slowly rotates her wrist palm-down to palm-up, presenting the 12 cm embroidered cuff: the diamond zari lattice with navy and red flowers and the line of gold sequins; the 2 gold bangles slide down to the cuff and clink; her eyes drop to the cuff and back up to the lens. END STATE: cuff sharp in frame, bangles settled against it.
6.5-8.8s - FRAME 5 - smooth pull-out from 18 deg back to 47 deg FOV, full-length: she lowers her arm and takes one slow half-turn on the spot to her right, 180 degrees over 1.2 seconds, then turns back to face the camera over 1.1 seconds; the organza kurta flares 15 cm and swings, the sheer dupatta lifts off her shoulder and trails 30 cm behind her turn, the potli swings on her left wrist; at the far point of the turn the gold paisley panels on her pant hems catch the rim light. END STATE: facing the camera, kurta and dupatta settling.
8.8-10.0s - FRAME 6 - FULL-LENGTH, 47 deg FOV, locked: she stops square to camera, weight on her right leg; the dupatta front end drops back to her knee and the kurta hem stills; she looks straight into the lens with a real smile and holds. END STATE: still, centred, full-length, the plaster block soft behind her camera-right, clean white space above her head.

PHYSICS
Fuchsia silk organza is crisp and light: it swings out on the turn and settles in 0.6 seconds, catching small sheen highlights. The emerald organza dupatta is lighter still: it floats wider and slower than the kurta and settles in 1.0 second. The straight pants hold their line. Hair moves on the turn and settles in 0.8 seconds. Jhumkas sway and settle; the bangles slide and clink. Soft contact shadow under her juttis on the white floor.

LIGHTING
High-key studio light, 5600K. Large soft key from camera-left at 45 degrees, white bounce fill camera-right, soft rim from behind camera-right outlining her hair and the organza edges; the white cyc evenly lit; haze 0%. The light keeps the same direction and level for the whole take; the zari, sequins and kundan catch small highlights as she moves.

WARDROBE
Exactly as @Image 1: fuchsia silk organza kurta, straight A-line just below the knee, round neckline with a short centre notch, full-length sheer sleeves; antique gold zari, dabka and sequin yoke with paisleys and navy-blue thread flowers over both shoulders and the centre oval medallion; the kurta body below the medallion is plain fuchsia organza, front and back; small gold sequin flower butis only on the sleeves; 12 cm cuff bands of gold zari with a diamond lattice and navy and red flowers. Fuchsia straight cigarette pants with gold zari paisley panels on the lower 30 cm. Sheer emerald organza dupatta over her right shoulder with a fine scalloped gold zari edge and a small pink tassel at each corner. Embroidery stays sharp and identical through the whole take.
STYLING: small antique gold kundan maang tikka with one emerald drop on the centre parting; antique gold jhumkas with small emerald drops; no necklace; 2 thin antique gold bangles on each wrist; 1 slim gold ring on the right hand; small emerald silk potli with gold zari on the left wrist; antique gold embroidered juttis. Hair open, soft waves, centre parting. Soft natural makeup: rose lips, thin black kajal, light blush. Clean bare forehead under the maang tikka with no bindi.

STYLE
Photoreal fashion reel, natural skin texture with visible pores, true-to-life fuchsia and emerald, crisp embroidery, fine grain.

OUTPUT SETTINGS
9:16 vertical, real-time throughout.

POSITIVE LOCKS / HOLD FOR THE FULL TIMELINE
Same face as @Image 1 for the whole take; one woman in frame.
Outfit identical throughout: gold yoke and centre medallion, plain kurta body, embroidered cuffs, gold paisley pant hems, emerald dupatta with pink tassels.
Same jewellery throughout: emerald-drop maang tikka and jhumkas, 2 gold bangles on each wrist, emerald potli on the left wrist, gold juttis.
The lower part of the frame (69-76% height) shows calm pants, floor or white cyc in the full-length moments.
Clean frame with no text, captions or watermark. Vertical 9:16 throughout.
```
Status: [x] prompt given  [ ] user pasted video (reel-NN)  [ ] logo stamped / promoted
