# Image shots - lock notes, character sheet, 4:5 stills

## Lock Notes (write once per shoot at the top of prompts.md, reuse verbatim)
```
IDENTITY LOCK - <Model>: <age range>, <face shape>, <skin tone>, <eye shape>, <brows>, <nose>, <lips>,
<hair: length, parting, texture, colour>, <build / height impression>, <unique marks>. Face 100% matches the
model reference; natural skin texture with visible pores, no reshaping.
OUTFIT LOCK - <outfit name>: pieces: <top / kurta / blouse> + <bottom: dhoti skirt / pants / skirt> + <dupatta / jacket>.
Top: <silhouette>, <neckline>, <sleeve length + style>, <length to hip/knee>, <closure>.
Bottom: <type>, <drape / pleats / dhoti cowl direction>, <length>, <waistband>.
Colour: <main colour name + hex>, <secondary + hex> (garment colours from the outfit photo; accents named from References/colorPallete.md). Fabric: <cotton silk / chanderi / georgette / organza>,
<sheen: matte / soft sheen / high sheen>, <weight: flowy / structured>, <transparency>.
Handwork: <technique: zari / gota / mirror / thread / sequin / block print>, <motif>, <exact placement:
neckline yoke, sleeve hem 5 cm band, centre-front buta grid, hem border>, <density>, <thread colour>.
Borders: <where, width, colour>. Jewellery / styling: <earrings, bangles, footwear> (only if in refs or asked).
Every piece, colour, motif and placement stays exactly as in the outfit reference.
LOCATION ANCHOR - <location>: foreground / midground / background, light source + direction + Kelvin.
```
Critical small details (motif shape, border colour, button count) are stated in words even though the
image shows them: models drop small details.

## Character sheet (Gate 2 -> CharacterSheet/)
One image, **3 panels side by side on a neutral soft grey background**. It is the identity + outfit anchor
for every later image and reel, so the outfit must be 100% the provided outfit image.

**Job sheet-01** - Seedream (reference images, per the registry; now `seedream_v5_pro`), aspect **16:9**, 2k.
Attach (in order): @Image 1-2 = model photos (face front + full-length), @Image 3+ = outfit photos (front,
back, side, embroidery / handwork close-ups), max 10 refs in total: if there are more outfit photos, keep the
front, back and the sharpest embroidery close-ups.
```
Fashion character reference sheet: one image divided into three equal vertical panels side by side, separated
by thin even gaps, on a seamless neutral soft grey studio background (flat mid-light grey, no gradient, no
props). Soft even high-key light 5600K from the front-left 45 deg with a large fill, gentle contact shadow
under the feet in panels 1 and 2, true-to-life fabric colour.

PANEL 1 (left) - full-length FRONT view of the woman wearing the outfit, standing straight, arms relaxed
slightly away from the body so the silhouette and side seams read, feet and shoes fully visible. Framed from
the neck down to the shoes: the head is outside the top edge of the panel.
PANEL 2 (centre) - full-length BACK view of the same woman in the same outfit, same stance, shoes fully
visible. Framed from the neck down to the shoes: the head is outside the top edge of the panel.
PANEL 3 (right) - close-up FRONT view WITH the head: face, hair, neckline and the upper outfit, framed from
just above the head to the waist, looking into the lens with a calm, relaxed expression.

@Image 1 / @Image 2 = <Model> - face, hair, skin tone and build; 100% matches the reference.
@Image 3 ... @Image N = <outfit> - the outfit is exactly this garment: every piece, cut, colour, fabric
texture and sheen, how the fabric falls and flows, and every embroidery / handwork motif in its exact
placement, density and thread colour, front AND back; 100% matches the reference.
<IDENTITY LOCK> <OUTFIT LOCK>
Shoes: <from the outfit refs; else simple <colour from colorPallete.md> juttis / heels that suit the outfit>.
The outfit, dupatta drape and shoes are identical in all three panels. Photoreal fashion catalogue
photograph, crisp fabric texture, embroidery in sharp focus. Clean panels with no text, labels or logo.
```
Background: the neutral soft grey comes from the "Production neutrals" row of `References/colorPallete.md`.

**Gate checklist (write it in prompts.md, then show the user):**
- [ ] 3 panels: front headless with shoes / back headless with shoes / close-up front with head
- [ ] neutral soft grey background, no props, no text
- [ ] face (panel 3) matches every model photo
- [ ] every garment piece present; cut, neckline, sleeves, hem length match
- [ ] colours match the outfit photos
- [ ] embroidery / handwork: same motifs, same placement, same density, front and back
- [ ] fabric texture, sheen, weight and the way it falls match
- [ ] dupatta drape identical across panels; hands correct (5 fingers); no warping
Fix one detail per attempt (Seedream edit per the registry: `is_inpaint: true`, the sheet first, then the
outfit close-up, describe only the change; or attach the corrected crop and re-run). Never move on until the user confirms the sheet.

**Reel start frame (built at Gate 4, from the confirmed sheet):** 9:16 full-length hero of the model in the
location, refs = sheet + outfit photos + location; used as `start_image` for the reel when a clean first
frame is needed.

## Still prompt structure (4:5)
Order: subject + pose -> setting (fg / mg / bg) -> camera (shot size, FOV deg, height, angle) -> light
(source, direction, Kelvin) -> colour / grade (material + light + role) -> mood in visible terms -> locks ->
space for text -> output.
Keep the creative part under ~150 words so the locks carry weight. Positive phrasing only.

Generate at **4:5 straight out of the model** (latest Seedream, `width 1080` / `height 1350`, per the registry).
Never plan a crop. Compose the full frame: head and shoes inside with breathing room.

Template:
```
<SHOT TYPE>, 4:5 vertical frame. <Model> <pose with hands and weight described>, <gaze target>.
Setting: foreground <...>, midground <subject placement>, background <...>.
Camera: <shot size>, <FOV deg from table: 84 / 63 / 47 / 29 / 18 / 12>, lens at <height>, <angle>.
Light: <source> from <direction>, <Kelvin>K, <fill / shadow quality>, <haze %>.
Colour: <outfit colour> echoed by <prop / flower / wall in a colorPallete.md colour> catching <light>; <grade: warm vintage / clean true colour>.
@Image 1 = confirmed character sheet: identity (panel 3) + outfit front (panel 1) and back (panel 2), 100% matches. @Image 2 = outfit close-up: embroidery placement.
@Image 3 = pose reference: body pose and framing only; its face, outfit, background and light are not inherited.
<IDENTITY LOCK> <OUTFIT LOCK>
Embroidery on <placement> fully visible and in sharp focus; hands clear of it.
Clean negative space in the <upper third> for a title; the lower-centre of the frame (83-94% height) is calm
floor / lawn / plain fabric so the logo sits clear of embroidery and the hem.
Photoreal fashion editorial photograph, natural skin texture, true-to-life fabric colour, fine film grain.
```

## Default carousel set (when no pose references for the category)
| # | Shot | Camera | Purpose |
|---|---|---|---|
| 01 | Hero full-length, centred, symmetrical | WS 47 deg, chest height | the scroll-stopper / cover |
| 02 | Embroidery detail (yoke / border) | ECU 12-18 deg, shallow DoF | craft proof |
| 03 | Movement: mid-step or dupatta caught mid-swing (gentle) | MS 29 deg, 1/500 freeze | life + drape |
| 04 | Portrait, head + shoulders, jewellery + neckline | MCU 18 deg | face + connection |
| 05 | Location wide, subject small and centred, architecture framing | EWS 63-84 deg | world / occasion |
| 06 | Back / side silhouette | WS 47 deg | full garment truth |
| 07 | Hands: bangles / mehendi touching fabric, or flat-lay of outfit on marble / cloth | top-down 47 deg | texture + save-worthy |

Category hints:
- **Coord Set with Dhoti** - show the dhoti cowl drape in motion (03) and side (06); seated on palace steps works.
- **Coord Set with Pants / Skirts** - walking shots, hands in pockets if the set has them, skirt flare in a slow half-turn.
- **A-Line Kurti** - everyday elegance: chai-glass props, window light, doorway frames.
- **Anarkali Suit** - the flare: half-turn at 1/500, low angle 47 deg, dupatta over one shoulder, heritage drama light.
- **Christmas** - warm fairy-light bokeh, pine + marigold mix, red / green / gold accents echoing the outfit, cosy-festive not costume.

## Common failures and fixes
| Failure | Fix |
|---|---|
| Embroidery simplified / moved | add a close-up ref, state motif + placement in words, tighter shot, inpaint |
| Face drifts in wide shots | add the face photo as an extra ref, use 47 deg or tighter, or composite from a portrait take |
| Colour shifts warm under golden light | state "fabric keeps its true <colour #hex> under the warm light", lower Kelvin to 4500K |
| Extra fingers / hand melts into dupatta | describe each hand's exact job, keep hands away from the dupatta edge |
| Wrong ratio | regenerate at 4:5 (never crop / outpaint); if Seedream keeps missing 4:5, report via the miraya-higgsfield-models skill |
| Logo covers embroidery / hem | `relogo --raise N`; next time compose with calm lower-centre (floor, lawn, plain fabric) and the hem above 82% height |
