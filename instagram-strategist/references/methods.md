# Offline methods

Run Python 3.9+ from the skill directory. Pass UTF-8 data through stdin or a file redirect. Keep third-party text out of shell commands. All modes print JSON.

- python3 scripts/ig.py hook < openings.txt ranks one opening per line. Score = 60% mean + 40% minimum minus 15 per flagged pattern, bounded to 0–100. Strong needs 70 overall, minimum 55 and no flag. Judge length (5–12 words favored), concrete markers, consequences, early information and direct address. These small English/Turkish word lists miss inflections, visual hooks and nuance. Explain overrides. Never interpret scores as probability.
- python3 scripts/ig.py beats --wpm 145 < spoken.txt estimates cumulative seconds per spoken line. Add pauses and silent shots separately. Recheck after cuts.
- python3 scripts/ig.py caption < draft.txt previews 125 characters as a rough editorial window, counts hashtags and flags stock phrases. Compare cleaned text with the original and preserve meaningful typography.
- python3 scripts/ig.py audit < posts.csv ranks by views divided by typical views. Use one row per post. Use integer counts without separators. Blank means unknown. Use consistent format labels and a matched observation window such as 7d after posting.

```csv
account,post,views,format,window,baseline,reach,sends
demo,p1,18000,reel,7d,3000,12000,240
demo,p2,4500,reel,7d,3000,3000,90
```

Require account, post and views columns. Prefer a supplied baseline from 12 recent comparable posts excluding the target. Otherwise use the median of at least three other posts in the account, format and window group. Mark fewer than 12 peers as provisional. Exclude promoted posts or analyze separately. Null means insufficient evidence or undefined ratio. Sends per reach is a fraction. Multiply by 100 for percent. Do not substitute shares for sends silently. In the example p1 wins on relative views (6×), p2 on send rate (3% versus 2%).

For research record date, link, first scene, words and accessible counts. Prefer the past 30 days for current signals. Use 3× as a lead for investigation. Without baselines describe structure only. Check collaboration, post age and distribution before attributing results to an opening.

## Profile rubric

Assign 0, half or full credit for each visible item with evidence. Score only observable points and report coverage. Never normalize partial evidence to a full score.

- 10 each for recognizable avatar, searchable name, clear audience, specific promise, credible proof, working destination, clear next step and consistent recent topics.
- 5 each for readable handle, useful highlights, introductory pin and legible covers.

## Private continuity

Use existing user-provided records when available. For requested ongoing tracking, keep a separate private record per account in an authorized private location outside the skill and public project. Store the voice summary, goal and dated rows using the schema above plus hypothesis, changed variable and decision. Update by post and measurement window. Compare at equal ages and revise the next plan based on repeated evidence. Never retain raw conversations or credentials. If storage is unavailable, return a compact record for reuse and state that persistence is unavailable.
