# Ria - model reference

## Identity spec (the IDENTITY LOCK wording for every shoot with Ria)
| | |
|---|---|
| Ethnicity | Indian woman |
| Age | not specified by the user (Soul usually renders mid-20s); add here if wanted |
| Height | 5'4" (163 cm) |
| Weight / build | 60 kg, soft medium build, natural feminine proportions |
| Hair | jet-black, sleek straight, shoulder length, side parting on her right; long face-framing layers at the front (cheekbones past the jaw); deep U-cut at the back (user, 2026-11-22). Picked sheet 02 shows a bob: the haircut in these words wins |
| Eyes | brown |
| Complexion + undertone | golden-brown complexion with olive undertones |
| Face notes | natural brows, minimal natural makeup |
| Wardrobe on this sheet | plain white half-sleeve crew-neck tee, blue denim jeans, plain white sneakers (References/Models only) |

## Job model-sheet-01 - Soul 2.0, 16:9, 3 panels, 1 output
Model: `soul_2` (Higgsfield Soul 2.0) | aspect **16:9** | quality **2k** | count **1** | no image reference, no style (General)
Prompt:
```
Model reference sheet of one woman: a single 16:9 photograph divided into three equal vertical panels side by
side with thin even gaps, on a seamless flat neutral soft grey studio background (no gradient, no props, no
text, no logo). Soft even high-key studio light, 5600K, from the front-left at 45 degrees with a large fill,
soft contact shadow under the feet in panels 1 and 2.
THE WOMAN: an Indian woman, 5'4" (163 cm) tall, about 60 kg, soft medium build with natural feminine
proportions; golden-brown complexion with olive undertones, even and natural; brown eyes; medium-length black
hair, soft and straight with a slight natural wave, falling just past the shoulders, worn open; natural brows,
minimal natural makeup, short natural nails.
WARDROBE, identical in all three panels: plain white half-sleeve crew-neck cotton tee, untucked, no print or
logo; mid-blue straight-fit denim jeans, full length; plain white canvas sneakers. No jewellery, no bindi, no
watch, no bag.
PANEL 1 (left): full-length FRONT view, standing straight, weight even on both feet, arms relaxed slightly
away from the body, framed from the neck down to the shoes; the head and face are outside the top edge of
the panel.
PANEL 2 (centre): full-length BACK view, same stance, framed from the neck down to the shoes; the head is
outside the top edge of the panel, the ends of her black hair visible below the neck.
PANEL 3 (right): close-up FRONT view WITH the face, from just above the head to mid-chest, looking straight
into the lens, calm relaxed expression, lips closed, face evenly lit.
The same woman, same body, same clothes in every panel. Photoreal fashion catalogue photograph, natural skin
texture with visible pores, true-to-life skin and fabric colour, sharp focus.
```

## Check (each candidate)
- [ ] 16:9, 3 panels: front without face / back without face / close-up front with face
- [ ] golden-brown skin with olive undertone (not pink, not grey), brown eyes, black hair just past the shoulders
- [ ] 5'4", 60 kg soft medium build reads in panels 1 and 2 (not runway-thin)
- [ ] white half-sleeve tee, blue denim, white sneakers; nothing else worn
- [ ] same body and proportions in panels 1 and 2; neutral soft grey, no text

## Candidates and pick
Run 2026-11-22: `soul_2`, 16:9, 2k, batch 4 (4 credits). Prompt as above, with the background named as
Sheet Grey #D4D4D2 (from `References/colorPallete.md`). Job ids: 4cc1789a, 110ee252, e05a2e3f, ec880dd6.

| File | Verdict | Picked |
|---|---|---|
| `_candidates/Ria - model-sheet-01.png` | PASS. Layout correct (head out of frame in panels 1+2), golden-brown skin, brown eyes, wavy black hair at the shoulders, nothing worn except tee, denim and sneakers. Minor: the sneakers are canvas high-street style with a thin dark toe line, and the build is slightly slimmer than 60 kg | recommended |
| `_candidates/Ria - model-sheet-02.png` | PARTIAL. Layout correct and the face is clean. But the sleeves run to the elbow, she wears a gold bangle on each wrist (spec says no jewellery), the hair is a chin-length bob, and the build is slim | |
| `_candidates/Ria - model-sheet-03.png` | FAIL on layout: the face shows in panels 1 and 2. The build is the closest to a 60 kg soft medium, but the tee has cap sleeves and the sneaker heels carry text | |
| `_candidates/Ria - model-sheet-04.png` | FAIL: the face shows in panels 1 and 2, she wears bracelets on both wrists, the hair is a bob, and her face in panel 3 looks different from her face in panel 1 | |

Picked: `Ria - model-sheet-02.png` (user choice, 2026-11-22), moved up to `References/Models/Ria/`. Use it for face, skin tone and build; take the hair from the identity spec above.
