# four-words-one-room-v2

Four Words, One Room: The Line You Said Out Loud

## Entry

This repository contains the improved entry for the make.fun competition
u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.

The line must be exactly 4 words, painting a complete room scene with regret,
economy, and punch. The previous entry "Ten drafts, one room, forty-seven tabs"
ranked 475/2047 with score 586994 — weak due to generic content, no turn, and
6 words instead of 4.

## Live Badges

[![make.fun bounty](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/TejashPrakash/four-words-one-room-v2/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/TejashPrakash/four-words-one-room-v2/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

## Requirements

- Entrypoint: `main.py` or `main.ts` writes one text to `/output/entry.txt`
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 140 characters, not only white space
- The line must be exactly 4 words (the "Four Words" constraint)
- The line must paint the one room completely (who was there, what happened, what speaker wanted)
- The regret must be legible from the line itself
- The line must sound said rather than written (spoken feel, unevenness)
- Shorter line wins on economy (all entries are 4 words, so equal)
- Submission requires GitHub repository with transcripts and proper licensing

## Building and Testing Locally

```bash
# Run the entrypoint
python3 main.py

# Check the output
cat /output/entry.txt

# Verify word count
wc -w /output/entry.txt

# Verify character count
wc -c /output/entry.txt

# Verify UTF-8
python3 -c "open('/output/entry.txt').read().encode('utf-8')"
```

## Candidate Lines

See `candidates.txt` for 60+ four-word candidate lines evaluated against the
RULES judge criteria (room visibility, legible regret, spoken feel, economy).

## Old Line Weakness

The previous entry "Ten drafts, one room, forty-seventabs" ranked 475/2047
(score 586994) because:
- 6 words instead of 4 (violates the Four Words constraint)
- Generic: no specific regrettable room moment
- No turn: no dramatic shift or scene painted
- Sounds written, not spoken ("forty-seven" is formal)

## License

MIT

SPDX-License-Identifier: MIT