# Feedback loop - generationScore.md -> _learnings.md -> next shoot

## The six axes (user-defined, score 1-5)
| Axis | 5 means | Typical levers when low |
|---|---|---|
| Character consistency | same face in every image and every reel shot | better sheet, add face photo ref, tighter FOV on face, fewer wide shots, 2.5 sheet reuse |
| Camera movement | motivated, smooth, on-brand (symmetry, slow push, dolly) | simpler moves, km/h speeds, locked-off, fewer cuts, state "no drift mid-segment" |
| Outfit and embroidery / design consistency | every piece, motif and placement matches the product; jewellery, shoes and hairstyle unchanged from the sheet | close-up refs, words for small details, moderate motion, inpaint fixes, shorter clips |
| Font colour palette | text, grade and logo on-brand, readable, matches outfit | colours strictly from References/colorPallete.md (sampled from outfit, matched to palette), contrast pairs listed there, safe zones, logo per logo-spec.md (raise if it covers detail) |
| Lighting | one believable source, flattering skin, true fabric colour | single source + Kelvin, haze %, "fabric keeps true colour" lock |
| Character movement | alive, natural, outfit-safe | ACTING TASK with real goal, fewer poses, weight + fabric physics, one hero move |

Score meaning: 1 unusable, 2 major fixes, 3 OK with fixes, 4 post-ready with tiny notes, 5 perfect.

## Who fills what
- Claude writes a self-score + one-line reason per axis after review, and a "Next time" list.
- The user fills "Your score" + notes. **User score always wins.** Empty user score = not yet rated; use Claude's
  self-score only as a weak signal.

## Turning scores into rules (_learnings.md)
After a shoot is rated, add 1-5 rules. Each rule:
```
- [axis] [scope: all | model:Ria | outfit:<name> | location:<name> | category:<name> | model-id:<id>]
  RULE: <do this>  (because: <score + note, shoot name, date>)  status: TRIAL
```
- Keep rules short and actionable. Merge duplicates; when a later shoot using a rule scores >= 4 on that axis,
  set status CONFIRMED. If a rule is followed and the axis still scores <= 2, mark it FAILED and write what to try instead.
- Also keep a "What worked (keep verbatim)" section: exact prompt lines that scored 5.
- Never delete the user's words; quote them.

## Real-world results (after posting)
`generationScore.md` measures how good the generation was. How it **performed** on Instagram goes into
`Performance/posts.csv` (reach, likes, saves, shares, profile visits per post) when the user shares the numbers
or a new export; then update the rules in `Performance/insights.md`. Both loops are read at Gate 0.

## Applying at Gate 0
- Load all CONFIRMED rules for this shoot's scope, and TRIAL rules for weak axes.
- For each axis with average < 3.5 across the last 3 rated shoots, add an explicit countermeasure in the
  prompts and mention it in the chat.
- Mention in one line which learnings you applied.
