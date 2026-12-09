#!/usr/bin/env python3
"""Entrypoint for Four Words, One Room v2 competition.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt
if the env var is not set. Enforces the gate: UTF-8 text of 1 to 140 characters,
not only whitespace, and exactly 4 words.
"""

import os
import sys

# Determine output directory
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

# Select a candidate line - for demo, use the first valid 4-word line
# In practice, this would be the result of the agent's build process
candidate_lines = [
    "I locked us out",
    "I guessed the surprise",
    "I messed up bad",
    "I sent the text",
    "I revealed the secret",
    "I made the mistake",
    "I took the blame",
    "I shared the secret",
    "I let it slip",
    "I really messed up",
    "I regretted the words",
    "I regretted the speech",
    "I regretted the moment",
    "I regretted the thing",
    "I regretted the action",
    "I regretted the choice",
    "I regretted the decision",
    "I regretted the move",
    "I regretted the step",
    "Door locked us out",
    "Text sent to wrong",
    "Foot in mouth moment",
    "Really messed up bad",
    "Lights dimmed room quiet",
    "Door half open stared",
    "Window open night breeze",
    "Table set dinner party",
    "Glasses clinked toast raised",
    "Music played softly background",
    "People turned heads listening",
    "Smiles faded awkward silence",
    "Laughter died sudden silence",
    "Conversation stalled awkward pause",
    "Topic changed sudden shift",
    "Story interrupted abrupt stop",
    "Joke attempted fell flat",
    "Pun delivered groans echoed",
    "Quip attempted eye rolls",
    "I whispered room quiet",
    "I shouted room echo",
    "I laughed room silent",
    "I cried room silent",
    "Screamed room quiet",
    "I wept room quiet",
    "I celebrated room quiet",
    "I toasted room quiet",
    "I thanked room quiet",
    "I apologized room quiet",
    "I excused myself room",
    "I owned my error",
    "I owned my mistake",
    "I took responsibility for",
    "I accepted consequences of",
    "I faced the music",
    "I heard the silence",
    "I felt the silence",
    "I sensed the silence",
    "I noticed the silence",
    "I observed the silence",
    "I endured the silence",
]

# Select the line to submit (first one for demo)
line = candidate_lines[0]

# Enforce gate: must be 1-140 characters, not just whitespace, exactly 4 words
words = line.split()
if len(words) != 4:
    print(f"ERROR: Line has {len(words)} words, must have exactly 4", file=sys.stderr)
    sys.exit(1)

text = " ".join(words)  # Rejoin with single spaces
char_count = len(text)

if char_count < 1 or char_count > 140:
    print(f"ERROR: Line has {char_count} characters, must be 1-140", file=sys.stderr)
    sys.exit(1)

# Check not just whitespace
if not text.strip():
    print("ERROR: Line is only whitespace", file=sys.stderr)
    sys.exit(1)

# Check UTF-8
try:
    text.encode("utf-8")
except UnicodeEncodeError:
    print("ERROR: Line is not valid UTF-8", file=sys.stderr)
    sys.exit(1)

# Write to output file
output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(text)

print(f"Wrote entry to {output_path}: '{text}' ({char_count} chars, 4 words)")