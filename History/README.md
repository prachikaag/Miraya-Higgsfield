# History - Miraya's past Instagram content

Every image and video from the Instagram account export (`~/Desktop/Miraya`, generated 19 Jul 2026),
renamed with its posting date so it sorts in time order.

```
History/
  index.csv                 one row per asset: file, category, date, caption, music, collaborators,
                            reach, impressions, likes, comments, saves, shares, profile visits, source, note
  Instagram/
    Posts/<YYYY-MM>/        feed posts (64 files; 43 have metrics)
    Reels/<YYYY-MM>/        31 reels (captions, music, collaborators; the export has no reel metrics)
    Stories/<YYYY-MM>/      43 stories
    Archived Posts/<YYYY-MM>/
```

- **Performance data only.** This old content is low quality: its numbers are used to set baselines to beat;
  its look is never copied. Shots the user likes can be approved one by one in `../Performance/liked-shots.md`.
- `References/` always takes precedence over anything from History, including the performance rules.
- The analysis of what performed is in `../Performance/insights.md` (read by the content skill).
- Product photos and "Instagram ideas" references from the export were moved by the user into `References/`
  (Outfits, Pose reference for still shots, VideoReference). `index.csv` points to their new location, and the
  `note` column says where each one went or if it was removed.
- Not imported, on purpose: images inside private DM conversations (other people's messages) and the
  export's own Instagram icon.
- Files may show as iCloud placeholders on this Mac (Desktop sync with "Optimise Mac Storage"); they download
  when opened.
