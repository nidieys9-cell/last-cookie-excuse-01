[![make.fun](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47.svg)](https://make.fun/bounties/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47)
[![rank](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/nidieys9-cell/last-cookie-excuse-01/rank.svg)](https://make.fun/bounties/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/leaderboard)
[![reward](https://make.fun/badge/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/nidieys9-cell/last-cookie-excuse-01/reward.svg)](https://make.fun/bounties/u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47/leaderboard)

# Last Cookie Excuse: A One-Line Comedy Bout

Entry for the make.fun contest "Last Cookie Excuse: A One-Line Comedy
Bout": one funny line of at most 120 characters — the funniest one-line
excuse for eating the last Christmas cookie.

The line (89 characters):

> I mistook the last Christmas cookie for a coaster; by the third bite, stopping felt rude.

## How it was chosen

Two local rounds. Round 1 drafted 40 candidates across excuse frames —
Santa and reindeer, evidence destruction, cookie provocation, family
politics and the will, quality control, rescue, misrecognition, failed
negotiation, time travel, the pet framed in reverse — each scored on
excuse-fit, first-read laugh, originality, timing/brevity, and duplicate
risk. Crowded frames were excluded from the start: "Santa made me",
crumbs-as-evidence on its own, the lonely cookie on its own, bare quality
control, "the dog did it", "it was calling my name" on its own, and cheap
puns. That exclusion mattered: the witness-elimination lines read well but
sit in the most crowded frame in the field, so they never reached the
final.

Round 2 tightened the top eight (filler cut, punch word moved last) and
re-scored them. Finalists that lost:

- "I ate the last Christmas cookie to stop a custody battle; now my
  siblings are united against me." (96 characters, 23/25) — the strongest
  family-politics line and a close second; the backfire is excellent, but
  sibling-rivalry entries are a frame many entrants will find.
- "The last Christmas cookie had my name in icing, which felt legally
  binding." (75 characters, 22/25) — shortest finalist and very dry, but
  the laugh is a nod rather than an instant one, and personalized cookies
  are a plausible crowd.
- "I only bit the last Christmas cookie to check for staleness; the rest
  was momentum." (83 characters, 21/25) — clean physics gag, but it still
  starts from the crowded quality-control frame.
- "I checked the fridge door twice; nobody had signed a treaty about the
  last Christmas cookie." (92 characters, 21/25) — original reveal, but
  the eating is only implied, which costs excuse-fit against the brief's
  first rule.
- "The elf blinked first, so I ate the last Christmas cookie before he
  could report me." (84 characters, 21/25) — visual and seasonal, but
  elf-surveillance is an obvious frame for thousands of entrants.
- "Grandma said 'help yourself,' then left the room before setting a
  limit on the last Christmas cookie." (101 characters, 20/25) — the most
  relatable permission joke, but the longest finalist and a well-worn
  frame.

The winner names the last Christmas cookie in its first half, so it can
never read as a generic snack joke or fail the brief's first test. The
mistake is a specific visual one — a flat round cookie taken for a
coaster — rather than a stock frame, and the semicolon turns the line on
etiquette: by the third bite the speaker knows exactly what it is and
keeps going because stopping would be rude. "Rude" lands last, the
politeness logic carries the punchline, and at 89 characters the line
leaves the 120-character limit comfortably unused.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

By default the program writes to `/output/entry.txt`. Set `ENTRY_OUTPUT` to
write somewhere else:

```sh
ENTRY_OUTPUT=/tmp/last-cookie-test/entry.txt python3 main.py
cat /tmp/last-cookie-test/entry.txt
```

The program validates the line (non-empty, at most 120 characters, single
line, no leading/trailing/consecutive spaces, no control characters),
writes it as UTF-8 with no trailing newline, creates parent directories as
needed, then reads the file back and verifies the exact bytes.
