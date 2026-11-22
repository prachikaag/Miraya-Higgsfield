# Miraya Instagram performance insights (@miraya_india)

Read by the `miraya-content-studio` skill at Gate 0 (planning), Gate 3 (shot list) and Gate 5 (captions).
Each rule below is backed by the numbers in `posts.csv`, `reels.csv` and `account.md`.
Assets referenced here live in `History/` (see `History/index.csv`).

**Data source:** Instagram account export generated 19 Jul 2026.
- Post-level metrics: 43 feed posts, 6 May - 28 Aug 2025.
- Account-level metrics (reach, interactions, audience): 20 Apr - 18 Jul 2025, compared with 20 Jan - 19 Apr 2025.
- **Gaps:** the export has **no per-reel or per-story metrics** (only captions, dates, music, collaborators) and no
  posting-hour activity. Reel conclusions below are therefore account-level, not per reel.

---

## Snapshot (20 Apr - 18 Jul 2025)
| Metric | Value | vs previous 3 months |
|---|---|---|
| Followers | 795 | +0.6% |
| Accounts reached | 656 | **-96.8%** |
| Reach from non-followers | 49.1% of reach | **-98.4%** |
| Impressions | 2,776 | -90.8% |
| Content interactions | 34 | -86.2% |
| Reels interactions | 23 (15 likes, 1 comment, 2 shares, 3 saves) | -85.9% |
| Profile visits | 361 | -36.9% |
| External link taps | 0 | -100% |
Typical feed post: ~200 accounts reached (roughly the follower base), 5-7 likes, 0 saves.
Across all 43 posts: **4 saves, 4 shares, 11 comments in total.**

## Audience
- **90.3% women.** Age: 25-34 **45.4%**, 35-44 **28.8%**, 45-54 13.7%, 18-24 6.7%.
- Cities: **Siliguri 41.1%**, Kolkata 6.2%, Guwahati 3.2%, English Bazar (Malda) 3.0%, Bangalore 2.8%.
- Countries: India 94.7%, **Nepal 3.6%**, USA 0.8%.
- Follower activity is flat across the week (700-711 active per day; Saturday highest).
This matches the store's target customer (woman 25-45, Siliguri / North Bengal).

---

## What worked and what did not (feed posts)

### 1. Clean photos beat graphic templates
| Format | Posts | Median reach | Median likes | Median engagement | Profile visits (total) |
|---|---|---|---|---|---|
| Clean photo of the outfit on a model, no graphics | 23 | 215 | **7** | **3.1%** | **135** |
| Photo + logo / text overlay | 2 | 244 | 8.5 | 3.9% | 4 |
| Graphic template (brown frame, collage, torn-paper text card, text-only card) | 18 | 204 | 5 | 2.2% | 36 |
- Top 4 posts by reach are all clean photos (904, 678, 478, 312 reached).
- The bottom post (37 reached, 0 likes) and the text-only "Desi Reverie" card (2 likes, 0 profile visits)
  are templates. Templates with a big logo, tagline, phone number and address in the frame underperform.

### 2. Faces, two models and close-ups drive interest
| Shot type | Posts | Median likes | Median engagement | Median profile visits |
|---|---|---|---|---|
| Two models together (sisters / friends interacting) | 2 | **12.5** | **5.2%** | **9** |
| Portrait / close-up with the face and the embroidered yoke | 7 | 9 | 4.1% | 4 |
| Seated, relaxed | 2 | 8 | 4.0% | 4.5 |
| Full-length standing | 10 | 6 | 2.8% | 2 |
| Embroidery detail with no face | 3 | 5 | 2.5% | 1 |
- Best profile-visit driver: close-up of a face + vivid multicolour embroidered yoke (31 visits from 478 reach).
- Best likes: clean full-length catalogue shot, red suit, chequered floor, glass backdrop (86 likes).
- Highest reach: yellow drape skirt + embroidered cape, full-length outdoors, greenery behind (904 reached).
- The Raksha Bandhan two-model shot (yellow + coral suits, talking to each other) had the best engagement of
  the festive posts (6.6%).

### 3. Splitting one look into many single posts dilutes reach
39 of 43 posts were the same look posted as 2-6 separate single-image posts within the same minutes,
with the same caption. Each got ~200 reach (the follower base) instead of one strong post.
Instagram favours **carousels** (people swipe = more time, re-shown to non-swipers).

### 4. Collaborations and local events
- The 6 posts of 3 July announcing the Sapna Kochar exhibition (Hotel Hiland, Siliguri) gave 3 of the top 4
  posts and **69 of the 135** profile visits that clean photos earned. 11 of 31 reels were collabs (co-author) with the exhibition and
  creators (diksha__ag x4, sapnakochar_exhibitions x4, annj_.17, tanisha__golyan, zerofilterzara).
- A local, dated reason to visit ("Siliguri, it's a DATE, 11th July, Stall A2") outperformed generic captions.

### 5. Festivals alone do not lift reach
Rakhi, Janmashtami, Ganesh Chaturthi and Mother's Day posts all landed at 164-286 reach, same as everything
else. The festive hook only helped when paired with two people interacting (Rakhi sisters).

### 6. Nothing is save-worthy yet
4 saves in 43 posts. Nothing gives a reason to save: no styling tips, no "how to drape", no details or price.

### 7. Reels were the discovery engine, and it stopped
Non-follower reach fell 98.4% and reels interactions fell 85.9% versus Jan-Apr 2025. Feed posts only reach
followers. Reels (and collabs) are where new Siliguri customers come from.

---

## Rules for generation (the skill applies these)

### Image shots (4:5)
1. **Clean photography only.** No frames, collages, torn-paper cards, text cards or decorative borders. The
   logo is the small bottom-centre stamp from `logo-spec.md`; no phone, address or tagline on the image.
2. **Lead the carousel with a face.** Slide 1 = portrait or three-quarter with the face and the embroidered yoke
   clearly visible, or a full-length hero with the face readable. Never open on a detail-only crop.
3. **Include a two-model frame when the shoot allows it** (two models in coordinated outfits interacting:
   adjusting a dupatta, laughing, sharing a secret). Highest engagement format in the data.
4. **One look = one carousel** (5-7 slides), never several single posts.
5. Embroidery details without a face go in the middle of the carousel, not first.
6. Backgrounds that worked: real outdoor greenery and terrace light, glass / reflective modern backdrops,
   chequered marble floors, warm hotel interiors. Bright, true colour; outfit is the brightest thing in frame.
7. Add one **save-worthy slide** per carousel: a close-up that shows the craft (embroidery, fabric) or a styling
   detail (dupatta drape, jewellery pairing). Text explaining it goes in the caption, not on the image.

### Reels (9:16)
1. Reels are for **reaching non-followers**: hook in the first 1.5s with a face + motion, not a logo or a title card.
2. Prefer **people interacting** (two models, a friend reacting, getting ready together) over a solo pose sequence.
3. Plan for a **collab**: write the reel so it can be co-authored with a creator or event (note it in the shot
   list so the user can invite them).
4. Music feel that was used: Desi / Indian pop, classic vocal pop (no per-reel metrics; treat as a default, not
   proven).

### Captions (`caption.md`)
1. First line: a **specific reason to care** (event, date, place, new drop, occasion), not a generic slogan.
   Generic lines ("Where elegance meets...", "Not just outfits...") performed no better than average.
2. Always name **Siliguri** and **Planet Mall**; Kolkata, Guwahati, Malda and Nepal are secondary audiences.
3. Spell the brand **Miraya** (6 old captions used "Miraaya").
4. Ask for a save or share when there is a save-worthy slide ("Save this for your next function").
5. Hashtags: 8-12. Keep the ones used consistently: #Miraya #MirayaSiliguri #SiliguriFashion #ShopLocal
   #EthnicWear #IndianWear #FestiveFashion, plus outfit- and occasion-specific tags.
6. Collab reels: write the caption so the co-author is mentioned in the first two lines.

### Posting plan (suggested to the user, not automated)
- 25-45 woman, Siliguri: post content for a festival or wedding peak 3-6 weeks before it.
- Past posts went out 08:30-12:30 IST. The export has no hourly activity data, so test evenings too.

---

## Keeping this file current
After a new batch is posted, paste its metrics (reach, likes, saves, shares, profile visits) into a new row of
`posts.csv` (or drop a new Instagram export in and ask Claude to re-import). Update the rules when a pattern
changes, and log it here:
| Date | Change |
|---|---|
| 2026-11-22 | Created from the Jul 2026 Instagram export (posts May-Aug 2025). |
