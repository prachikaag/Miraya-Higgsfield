# Logo placement - mandatory on every reel and every 4:5 image

The Miraya logo (`Logo/Studio-Project_optimized_500.png`) is ALWAYS added at the bottom centre of every
asset that goes into `Instagram Ready Shots`, and ONLY there. **Never on character sheets**, drafts, final
masters or any other file in Sample Generation or References. Never ask the image / video model to draw the logo.

## How it is applied (automatic)
`miraya.py promote` stamps it on every promoted file; `relogo` and `logo` re-apply it. The script:
1. Builds `Logo/miraya-logo-no-tagline.png` once (gold peacock + "MirayA" wordmark only, tagline removed,
   transparent padding trimmed; aspect ~1.50 so 200 px wide = ~133 px tall). Rebuilt if the source logo changes.
2. Computes size and position from the specs below (percentages, so any resolution scales).
3. Composites with 88% opacity + black drop shadow (30% x 0.88 = ~26% effective, 5 px blur, 2 px down).
4. Runs the CHECK BEFORE EXPORT list and stops on any failure.
5. Prints the final logo x, y (top-left corner from the frame's top-left), width, height. **Report these to the user.**

**Your manual job (image check 6):** open every promoted 4:5 image. If the logo covers the outfit's key
detail (embroidery, neckline, hem), run
`python3 <skill>/scripts/miraya.py relogo "<Shoot>" "<file name>" --raise N` with N = 1, 2, 3, 4 (each step
moves it up 40 px, same size and x; the script caps the bottom edge at y = 1100). For reels, also check
frames: if the logo sits on key embroidery for most of the reel, tell the user (the reel spec has no raise rule;
do not move it without asking).
Prompt tip: in reel and image prompts, keep the lower-middle zone (reels 69-76% height, images 83-94%)
calm, e.g. lawn, floor, plain fabric, so the logo has a clean seat.

---

## LOGO PLACEMENT SPEC - MIRAYA INSTAGRAM REELS (9:16)

Apply these rules exactly every time you place the Miraya logo on a reel frame.

CANVAS
- Frame size: 1080 x 1920 px (9:16). If the frame is a different resolution, scale all values proportionally (use the percentages).

LOGO ASSET
- Use the gold Miraya logo (peacock + "MirayA" wordmark).
- Remove or hide the tagline "Draping you in elegance, stitch by stitch" at this size. It is unreadable when small.
- Keep the original aspect ratio. Never stretch or squash.

SIZE
- Logo width: 200 px (18.5% of frame width).
- Height scales automatically from the width (about 150-170 px).
- Allowed range: 180-220 px wide. Never exceed 220 px.

POSITION
- Horizontal: centered. Logo center x = 540 px (50% of width).
- Vertical: logo bottom edge at y = 1460 px (76% of frame height from top), which is 460 px above the bottom of the frame.
- Logo center y is about 1380 px (72% from top).

SAFE ZONES (logo must never enter these)
- Bottom 440 px (y > 1480): Instagram username, caption, audio line.
- Right 150 px (x > 930): like, comment, share, save icons.
- Top 220 px (y < 220): Reels header and camera icon.
- Keep at least a 20 px gap between the logo and the bottom safe zone.

STYLE
- Opacity: 85-90%.
- Add a subtle drop shadow (black, 25-30% opacity, 4-6 px blur, 2 px offset down) so the gold stays readable on embroidery or busy fabric.
- No glow, outline, animation, or color change unless asked.

CHECK BEFORE EXPORT
1. Logo is horizontally centered (x = 540).
2. Logo bottom edge is at y = 1460 (±10 px).
3. Logo width is 180-220 px.
4. Logo does not overlap any safe zone.
5. Tagline is removed.
If any check fails, fix it before exporting.

OUTPUT
- Export at 1080 x 1920, same format and quality as the input.
- Report the final logo x, y, width, and height in pixels.

---

## LOGO PLACEMENT SPEC - MIRAYA INSTAGRAM FEED POSTS (4:5)

Apply these rules exactly every time you place the Miraya logo on a 4:5 image.

CANVAS
- Frame size: 1080 x 1350 px (4:5). If the image is a different resolution, scale all values proportionally (use the percentages).

LOGO ASSET
- Use the gold Miraya logo (peacock + "MirayA" wordmark).
- Remove or hide the tagline "Draping you in elegance, stitch by stitch". It is unreadable at this size.
- Keep the original aspect ratio. Never stretch or squash.

SIZE
- Logo width: 190 px (17.5% of frame width).
- Height scales automatically (about 140-160 px).
- Allowed range: 170-210 px wide. Never exceed 210 px.

POSITION
- Horizontal: centered. Logo center x = 540 px (50% of width).
- Vertical: logo bottom edge at y = 1270 px (94% of frame height from top), which is 80 px above the bottom of the frame.
- Logo center y is about 1195 px (88.5% from top).

SAFE ZONES (logo must never enter these)
- Bottom 60 px (y > 1290): edge breathing room.
- Bottom-left 120 x 120 px corner: tagged-people icon.
- Top-right 160 x 100 px corner: carousel counter (1/5).
- Left and right 40 px: trimmed when the profile grid crops to 3:4.

STYLE
- Opacity: 85-90%.
- Subtle drop shadow (black, 25-30% opacity, 4-6 px blur, 2 px offset down) so the gold stays readable on fabric or busy backgrounds.
- No glow, outline, or color change unless asked.

CHECK BEFORE EXPORT
1. Logo is horizontally centered (x = 540).
2. Logo bottom edge is at y = 1270 (±10 px).
3. Logo width is 170-210 px.
4. Logo does not overlap any safe zone.
5. Tagline is removed.
6. Logo does not cover the outfit's key detail (embroidery, neckline, hem). If it does, keep the same size and x, and move it up in steps of 40 px until it's clear, but never higher than y = 1100 for the bottom edge.

OUTPUT
- Export at 1080 x 1350, same format and quality as the input.
- Report the final logo x, y, width, and height in pixels.
