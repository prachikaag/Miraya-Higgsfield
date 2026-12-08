# Folder contract - inputs and outputs

## Inputs: `References/`

| Folder | Holds | Role in generation | Locked? |
|---|---|---|---|
| `Models/<Name>/` (e.g. Ria, Seema) | `model.md` (identity spec) + the model sheet: Soul 2.0, 16:9, 3 panels (full-length front without face, full-length back without face, close-up front with face), plain white half-sleeve tee + blue denim + white sneakers. `_candidates/` holds unpicked batch outputs. Real photos of a model are fine too | Identity. `@char_<name>` | YES - face, skin tone, hair, build |
| `Outfits/<outfit name>/` (e.g. brown co-ord set, purple dhoti skirt) | Product photos of the garment: flat, on hanger/mannequin, close-ups of embroidery, optional `details.md/.txt` with fabric + handwork facts; optional styling photos (jewellery, bangles, shoes, hairstyle) | Wardrobe + styling. `@outfit_<slug>` | YES - every piece, colour, motif, placement; styling locked once the character sheet is confirmed |
| `Locations/<location>/` (e.g. Garden outside Palace, Studio with White Background) | Photos of the set | Environment. `@loc_<slug>` | Layout + mood; light may be re-directed |
| `Pose reference for still shots/<Category>/` | Pose / framing references for 4:5 stills | Composition + pose only, never face or outfit | No |
| `VideoReference/<Category>/` | Reference reels (mp4/mov) or screenshots | Structure, pacing, camera moves, hook for the reel PROMPTS | No - rebuild every shot with our model + outfit |
| `colorPallete.md` | Brand colours (hex + names + role + where to use) | The ONLY colour source: text, graphics, grade accents, set dressing, colour words in prompts | YES - never invent colours outside it (garment colours come from the outfit photo) |
| `Fonts/English/`, `Fonts/Hindi/` | .ttf / .otf files | Text overlays only (never in AI prompts) | Use these files first |
| `../Logo/` | `Studio-Project_optimized_500.png` (gold peacock + wordmark + tagline); `miraya-logo-no-tagline.png` is generated from it | Stamped bottom centre on every reel + image per logo-spec.md | YES - never AI-generated, redrawn or recoloured |

**Categories** (shared names between `VideoReference` and `Pose reference for still shots`):
Coord Set with Dhoti, Coord Set with Pants, Coord Set with Skirts, A-Line Kurti, Anarkali Suit, Christmas.
New categories may appear; always list the folders instead of assuming this list.
Outfit -> category: match on garment type ("dhoti skirt" -> Coord Set with Dhoti; "co-ord set" with pants ->
Coord Set with Pants). Check the outfit photo before deciding. Festive themes (Christmas) stack on top of a
garment category: use the theme folder for set dressing and pacing, the garment category for poses.

**Reference tags** (use consistently in every prompt): `@char_ria`, `@outfit_brown_coord`,
`@loc_palace_garden`, `@sheet_<shoot-slug>`, `@pose1...`. If the user has saved Higgsfield Elements, use the
exact Element names instead. Otherwise images attached by hand are referenced in load order (`@Image 1`...);
list the load order in `prompts.md` so the user attaches them in that order.

### Looking at reference videos
Claude cannot watch video directly:
`python3 <skill>/scripts/miraya.py frames "<video>" [out_dir] [fps]` -> JPEG frames (default 1 fps, use 2-4 fps
for fast cuts) in a scratch folder, then Read the frames. Report a short **Reference Breakdown**: length, shot count + lengths, hook (0-1.5s), per shot
framing / angle / move / action / light, transitions, on-screen text style, music feel / beat drops.
Keep the structure and pacing; rebuild every shot with our model, outfit and location.

## Past content and performance
**`References/` always takes precedence over `History/` and over every rule derived from it**
(`Performance/insights.md`, `Performance/liked-shots.md`). If they conflict, follow the reference and say so.

| Folder | Holds | Used for |
|---|---|---|
| `History/` | every image / video from the old Instagram export, dated; `History/index.csv` has caption, music, collaborators and metrics per asset | **performance data only** (never a design reference; old content is low quality). Exception: shots the user approved in `Performance/liked-shots.md` |
| `Performance/` | `insights.md` (rules), `posts.csv` (43 posts ranked, format + shot type tags), `reels.csv`, `account.md` (audience, reach), `contact-sheets/` (posts ranked, for checking data, not for design), `liked-shots.md` (the only History shots allowed as design references) | Gate 0 planning, Gate 3 shot list, captions, baselines to beat |

## Outputs: `Generations/`

Shoot name: **`<Model> in <Outfit> (<Location>)`**, e.g. `Ria in brown co-ord set (Garden outside Palace)`.
Use the exact folder names from References so the shoot is traceable.

```
Generations/
  _learnings.md                                  <- running rules distilled from user scores
  Sample Generation/<Shoot>/                      <- every attempt, good and bad (working area)
    prompts.md                                   <- lock notes, every job (model, settings, refs, prompt), reviews
    CharacterSheet/<Shoot> - sheet-01.png ...    <- 3 panels on soft grey (front headless, back headless, close-up with head)
    ImageGenerations/<Shoot> - img-01.png ...    <- low-quality DRAFTS (1k)
                     <Shoot> - final-img-01.png  <- FINAL masters (Seedream max res) of the picked drafts
    VideoGenerations/<Shoot> - reel-01.mp4 ...   <- videos the USER generated and pasted (add-video); clean masters, no logo
  Instagram Ready Shots/<Shoot>/                  <- only approved, exact-size, post-ready files
    caption.md                                   <- reel caption + image/carousel caption + keywords
    generationScore.md                           <- Claude self-score + user score (feedback loop)
    ImageGenerations/<Shoot> - 01.png ...        <- 1080x1350 (4:5), carousel order, logo stamped bottom centre
    VideoGenerations/<Shoot> - reel-01.mp4 ...   <- 1080x1920 (9:16), logo stamped bottom centre
    */.sources.json                              <- which clean Sample file each ready file came from (for relogo)
```

Never overwrite an existing numbered file: the script always takes the next free number.
Never delete anything from `Sample Generation`; it is the record that explains the scores.
