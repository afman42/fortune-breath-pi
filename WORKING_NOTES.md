# Fortune in One Breath — working notes

## Design

Use only Python's standard library. A repository-root main.py holds one fixed
sentence, calls os.makedirs('/output', exist_ok=True), checks its character
count, and writes it to /output/entry.txt with explicit UTF-8 encoding and no
trailing newline. No clock, randomness, network, input, or dependencies are
needed. Preserve the existing MIT LICENSE and freshness metadata; add the
requested wallet to .makefun/owner.json. Do not create README.md.

## Candidate drafts and editorial scores

Scores are my subjective editorial comparisons, from 1 (weak) to 5 (strong),
with equal weight. The final criterion combines relevance to screens, speed,
and uncertainty in 2026. Counts use Python len(text), including spaces and
punctuation.

| # | Candidate | Characters | Fortune relevance | Wisdom | Memorability | 2026 relevance | Total / 20 |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | Let your doubt finish loading before you share your certainty. | 62 | 5 | 4 | 4 | 5 | 18 |
| 2 | Give your doubt a place to sit before your feed hands you a flag. | 65 | 5 | 5 | 5 | 5 | 20 |
| 3 | Keep one promise that no notification will remind you to keep. | 62 | 5 | 5 | 4 | 3 | 17 |
| 4 | Do not let autocomplete finish the sentence you live by. | 56 | 5 | 4 | 5 | 4 | 18 |
| 5 | Leave a little of your life too quiet for the algorithm to learn. | 65 | 5 | 4 | 4 | 4 | 17 |
| 6 | Before you refresh the feed, check what is growing at your feet. | 64 | 4 | 4 | 3 | 4 | 15 |
| 7 | When every screen offers a map, keep the right to get a little lost. | 68 | 4 | 4 | 4 | 4 | 16 |
| 8 | Let the cursor blink until the answer belongs to you. | 53 | 4 | 4 | 4 | 5 | 17 |

## Selection and separate implementation steps

Choose candidate 2: it makes room for uncertainty before a fast-moving feed
supplies a ready-made allegiance. Doubt sitting in a chair and a feed handing
out flags provide concrete, surprising images. The advice concerns how a
person reaches a conviction, rather than predicting an unverifiable outcome.

First implementation: write candidate 2 verbatim into main.py (65 characters).

Second implementation: replace "a place to sit" with "a chair" in a separate
edit. The concrete noun makes the image quicker to picture and easier to say
in one breath. The final wording retains the same meaning in 58 characters:

Give your doubt a chair before your feed hands you a flag.

## Verification plan

Run main.py, read /output/entry.txt as UTF-8, assert 1 <= len(text) <= 80 and
55 <= len(text) <= 78, confirm the exact sentence and lack of newlines, rerun
and compare the bytes, and validate the wallet metadata and required files.
Print the final character count and the full fortune.
