import itertools

# Generate 4-word lines that could be spoken regrets in a room
# Pattern: I [verb] [object] [prepositional/extra]
# or [subject] [verb] [object] [extra]

four_word_lines = [
    # I + verb + object + extra patterns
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
    "I truly regretted",
    "I immediately regretted",
    "I quickly regretted",
    "I regretted saying",
    "I regretted telling",
    "I regretted sharing",
    "I regretted the words",
    "I regretted the speech",
    "I regretted the moment",
    "I regretted the thing",
    "I regretted the action",
    "I regretted the choice",
    "I regretted the decision",
    "I regretted the move",
    "I regretted the step",
    # Verb + object + preposition patterns (no "I")
    "Door locked us out",
    "Surprise guessed correctly",
    "Text sent to wrong",
    "Secret revealed accidentally",
    "Mistake made publicly",
    "Blame taken honestly",
    "Secret shared openly",
    "It slipped silently",
    "Foot in mouth moment",
    "Really messed up bad",
    "Deeply regretted action",
    "Instantly regretted choice",
    "Regretted words spoken",
    "Regretted speech given",
    "Regretted moment lived",
    "Regretted thing done",
    "Regretted action taken",
    "Regretted choice made",
    "Regretted decision made",
    "Regretted move played",
    "Regretted step taken",
    # Contextual room scenarios
    "Lights dimmed room quiet",
    "Door half open stared",
    "Window open night breeze",
    "Chairs arranged conversation",
    "Table set dinner party",
    "Glasses clinked toast raised",
    "Music played softly background",
    "People turned heads listening",
    "Eyes met across room connection",
    "Smiles faded awkward silence",
    "Laughter died sudden silence",
    "Conversation stalled awkward pause",
    "Topic changed sudden shift",
    "Story interrupted abrupt stop",
    "Joke told dead silence followed",
    "Compliment given unexpectedly",
    "Criticism received surprising",
    "Question asked uncomfortable",
    "Answer given reluctantly",
    "Opinion shared unsolicited",
    "Advice offered unwanted",
    "Information leaked accidentally",
    "Rumor spread unintentionally",
    "Secret discovered accidentally",
    "Truth revealed painfully",
    "Fact corrected humbly",
    "Observation made quietly",
    "Opinion expressed respectfully",
    "Comment made casually",
    "Remark passed lightly",
    "Joke attempted fell flat",
    "Pun delivered groans echoed",
    "Quip attempted eye rolls",
    "Comment made wincingly",
    "Observation heard awkwardly",
]

# Verify and write
print(f"Total lines generated: {len(four_word_lines)}")

# Verify word counts
valid_lines = []
for line in four_word_lines:
    words = line.split()
    if len(words) == 4:
        valid_lines.append(line)

print(f"Valid 4-word lines: {len(valid_lines)}")

# Deduplicate
unique_lines = list(dict.fromkeys(valid_lines))
print(f"Unique valid lines: {len(unique_lines)}")

# Write to file
with open('candidates.txt', 'w') as f:
    for line in unique_lines:
        f.write(line + '\n')

print(f"Wrote {len(unique_lines)} lines to candidates.txt")