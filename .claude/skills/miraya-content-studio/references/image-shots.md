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
Borders: <where, width, colour>.
Every piece, colour, motif and placement stays exactly as in the outfit reference.
STYLING LOCK - <shoot>: (set at Gate 2 by the confirmed character sheet; identical in every image and reel)
Jewellery: earrings <type, metal, stones, size, drop length>; necklace <type, length, pendant>; bangles / kada
<count per wrist, metal, finish, which wrist>; rings <which fingers>; maang tikka <always: type, size, where it sits on the parting>;
nose ring / anklets / haath phool <if any, exact>. Metal tone: <yellow gold / antique gold / silver / oxidised>.
Handbag: <always: potli / clutch / bag>, <colour, fabric, embellishment>, <how she carries it: wrist, hand, shoulder>.
Shoes: <type: juttis / kolhapuris / block heels>, <colour>, <embellishment>.
Hair: <style: low bun / side braid / open waves>, <parting>, <hair accessory: gajra, pins, none>.
Face + hands: "no bindi" (bare forehead under the maang tikka; a bindi only if the user asked for one), <makeup: lip colour, kajal, blush>, <nails / mehendi / alta>.
Count, shape, metal, colour and position of every piece stay exactly as on the character sheet.
LOCATION ANCHOR - <location>: foreground / midground / background, light source + direction + Kelvin.
```
Critical small details (motif shape, border colour, button count, number of bangles, earring shape, metal
tone) are stated in words even though the image shows them: models drop or swap small details, and jewellery
is the first thing to drift between generations.

**Where the styling comes from (Gate 1):** styling photos in the outfit folder (the outfit worn with jewellery /
shoes) or any jewellery / shoe photos the user drops in `References/Outfits/<outfit>/` are used exactly. If
there are none, propose a styling set in words that suits the outfit and occasion: always maang tikka, bangles
and a handbag (potli / clutch / bag), plus earrings, shoes, hairstyle and makeup, never a bindi unless asked (metal tone matched to the
zari / embroidery, colours from `References/colorPallete.md`) and get the user's yes before the sheet. After
Gate 2 the character sheet is the authority for styling; the STYLING LOCK words are rewritten to match it.

## Character sheet (Gate 2 -> CharacterSheet/)
One image, **3 panels side by side on a neutral soft grey background**. It is the identity + outfit anchor
for every later image and reel, so the outfit must be 100% the provided outfit image.

**Job sheet-01** - Seedream (reference images, per the registry; now `seedream_v5_pro`), aspect **16:9**, 2k, 1 output (batch only if the user asks).
Attach (in order): @Image 1 = the model sheet from `References/Models/<Name>/` (@Image 2 = a crop of its
close-up panel if the face drifts), @Image 3+ = outfit photos (front,
back, side, embroidery / handwork close-ups), then jewellery / shoe / styling photos if provided. Max 10 refs
in total: if there are more, keep the outfit front, back, the sharpest embroidery close-up and one styling photo.
```
Fashion character reference sheet: one image divided into three equal vertical panels side by side, separated
by thin even gaps, on a seamless neutral soft grey studio background (flat mid-light grey, no gradient, no
props). Soft even high-key light 5600K from the front-left 45 deg with a large fill, gentle contact shadow
under the feet in panels 1 and 2, true-to-life fabric colour.

PANEL 1 (left) - full-length FRONT view of the woman wearing the outfit and all her jewellery, standing
straight, arms relaxed slightly away from the body so the silhouette, side seams, bangles and rings read,
feet, shoes and anklets fully visible. Framed from the neck down to the shoes: the head is outside the top
edge of the panel; the necklace below the collarbone is visible.
PANEL 2 (centre) - full-length BACK view of the same woman in the same outfit and jewellery, same stance,
shoes fully visible, the ends of the hairstyle visible where they fall below the neck, bangles visible on both
wrists. Framed from the neck down to the shoes: the head is outside the top edge of the panel.
PANEL 3 (right) - close-up FRONT view WITH the head: face, hairstyle and hair accessories, earrings,
maang tikka, nose ring if in the STYLING LOCK, no bindi unless the user asked for one, makeup, necklace, neckline and the upper outfit, one hand raised
lightly to the collarbone so bangles, rings and nails / mehendi read; framed from just above the head to the
waist, looking into the lens with a calm, relaxed expression.

@Image 1 / @Image 2 = <Model> - face, hair, skin tone and build ONLY; 100% matches the reference. Ignore the
white tee and denim she wears in these photos: she wears only the outfit below.
@Image 3 ... @Image N = <outfit> - the outfit is exactly this garment: every piece, cut, colour, fabric
texture and sheen, how the fabric falls and flows, and every embroidery / handwork motif in its exact
placement, density and thread colour, front AND back; 100% matches the reference.
<IDENTITY LOCK> <OUTFIT LOCK> <STYLING LOCK>
The outfit, dupatta drape, jewellery (same pieces, count, metal and position), shoes and hairstyle are
identical in all three panels; every piece of jewellery is in sharp focus. Photoreal fashion catalogue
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
- [ ] jewellery: earrings, necklace, maang tikka, bangles (count per wrist), rings, nose ring / anklets as in the STYLING LOCK, same in every panel
- [ ] handbag (type, colour, embellishment, which hand) as in the STYLING LOCK, in panels 1 and 2
- [ ] shoes, hairstyle + hair accessories, makeup, nails / mehendi as in the STYLING LOCK; no bindi unless the user asked
After confirmation, update the STYLING LOCK words to describe exactly what the sheet shows.
Fix one detail per attempt (Seedream edit per the registry: `is_inpaint: true`, the sheet first, then the
outfit close-up, describe only the change; or attach the corrected crop and re-run). Never move on until the user confirms the sheet.

**Reel start frame (optional image, only if the user wants one):** a 9:16 full-length hero still of the model
in the location (an image job, refs = sheet + outfit photos + location), listed in the reel prompt's attach
order so the user can use it as the start image when they generate the reel. Claude never generates the reel.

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
@Image 1 = confirmed character sheet: identity, hairstyle, earrings and makeup (panel 3) + outfit, jewellery
and shoes front (panel 1) and back (panel 2), 100% matches. @Image 2 = outfit close-up: embroidery placement.
@Image 3 = pose reference: body pose and framing only; its face, outfit, background and light are not inherited.
<IDENTITY LOCK> <OUTFIT LOCK> <STYLING LOCK>
Embroidery on <placement> fully visible and in sharp focus; hands clear of it. Jewellery, shoes and hairstyle
exactly as on @Image 1.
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
| Jewellery changes (extra / missing bangles, different earrings, gold turns silver) | state count + shape + metal in the STYLING LOCK, add a close crop of panel 3 / panel 1 as a ref, fix with a Seedream edit on just that area |
