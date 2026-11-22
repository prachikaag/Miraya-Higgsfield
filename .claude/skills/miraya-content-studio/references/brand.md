# Miraya - brand bible for content

## Identity
- **Miraya**, women's ethnic and occasion wear boutique, B-35 Planet Mall, Siliguri 734001, West Bengal.
- Instagram: **@miraya_india** (instagram.com/miraya_india/).
- Positioning: *curated contemporary ethnic*. Kurta sets, co-ord sets, dhoti and skirt sets, A-line kurtis,
  anarkalis, shararas, fusion and festive. Occasion-ready, fusion-friendly. NOT fast fashion, NOT overly
  western, NOT bridal-only.
- Edge vs the same-mall competitor (broad Indian + western): depth of ethnic curation, try-before-you-buy in store.

## Who we talk to
- Woman 25-45 in Siliguri and North Bengal (plus Sikkim, Darjeeling, Kalimpong, Jalpaiguri reach).
- Everyday-occasion buyer: Rs.2,000-4,000 sweet spot (kurta sets, co-ords).
- Premium occasion buyer: Rs.10,000-15,000 for weddings and festivals.
- Peaks: Feb-Mar (wedding season, Holi), Oct-Nov (Durga Puja, Navratri, Diwali), Dec (Christmas, winter
  weddings). Content for a peak should go out 3-6 weeks ahead.
- Never put internal numbers (margins, suppliers, sell-through) in any content. Prices only if the user gives them.

## Brand voice
Warm, confident, a little poetic, never salesy-shouty. English with light Hinglish / Hindi words
(shringaar, zari, rangrez, khwaab, kissa, mohini, roop, utsav). Short lines. One CTA. No em dashes.

## Visual style layer (blend; say which element comes from where)
- **Symmetry and order** - dead-centre subject, one-point perspective, generous headroom, locked-off frames,
  precise lateral dolly, straight push-ins, flat-lay inserts, palette matched to the outfit.
- **Heritage drama** - single-source window / diya light, painterly shadow, warm glow on zari and gold,
  deep vintage grade (oxblood, emerald, ivory, antique gold), macro on embroidery at 29-18 deg FOV,
  languid regal motion: slow head turn, dupatta adjusted, fingers grazing jewellery.
- **Indian grandeur** - palaces, havelis, jharokhas, arches, lotus pools, petals, diyas, golden backlight,
  light shafts through haze, low heroic angles, slow motion only at the peak moment, outfit-safe motion.
- **Everyday Indian texture (user's taste)** - lime-washed / peeling walls (aqua, terracotta, ochre, indigo),
  weathered doors with brass locks, scalloped arches, brass kettles, cutting-chai glasses, marigold,
  bougainvillea, mehendi / alta hands, gold bangles, hard sun with grille / arch shadows, bold colour
  clash (outfit against a contrasting wall), light film grain, slightly faded analog look.
In prompts, describe the LOOK in words. No director names, no film titles, no equipment brands
(Seedance rule). Never recreate a specific film scene or poster.

### Location presets
- **Garden outside Palace** - manicured lawn + sandstone / white palace facade with arches behind, low golden
  sun 4500K backlight, haze 15%, marigold or rose beds in foreground, outfit colour echoed in flowers.
- **Studio with White Background** - seamless white cyc, soft high-key key from camera-left 45 deg + large fill,
  5600K, gentle floor shadow, crisp e-commerce truth for colour and embroidery. Best for detail + catalogue slides.
- New location folders: describe from the photos as foreground / midground / background + light source.

## Colour palette - `References/colorPallete.md` is the ONLY source
Read `References/colorPallete.md` at the start of every shoot and use its names + hex codes for every colour
decision: text and graphics, grade accents, set dressing and colour words in prompts. Do not use hex codes from memory or from this skill. If the file is empty or missing,
stop and ask the user to fill it (do not invent a palette).
Text colour is ideally **sampled from the photo** (outfit, a flower, a wall) and then matched to the nearest
palette colour so type feels part of the image and stays on-brand. The logo is never recoloured.

## Fonts and graphics
- Use the actual files in `References/Fonts/Hindi` and `References/Fonts/English` first. If empty: Devanagari
  hero = Amita / Jaini (Google Fonts), English hero = Bodoni Moda caps or Cormorant Garamond, labels = Poppins / Mukta.
  User's known favourites: AMS Indu / Kartik / Afrin (calligraphic Devanagari), Pagkaki (condensed serif caps),
  Cinema Sunday (soft serif).
- One hero word or short phrase, large (50-90% frame width), on a strong photo. Max 2-3 fonts.
- Bilingual signature: Devanagari hero word + small English label tucked against it.
- Keep faces and key embroidery clear of text. Light grain, no drop shadows, no glossy effects.
- Reels safe zones (9:16): no important text in the top 220 px, the bottom 440 px or the right 150 px (Instagram UI).
- 4:5 feed: keep text inside the central 1:1 area if the post may be cropped in grid view.
- Logo: ALWAYS bottom centre on every reel and 4:5 image, exactly per `references/logo-spec.md` (applied by
  `miraya.py promote`). Never AI-generated, never recoloured, never moved to a corner.
- Hero text and labels must stay clear of the logo zone (reels: y 1300-1480 of 1920; images: y 1100-1290 of 1350).
