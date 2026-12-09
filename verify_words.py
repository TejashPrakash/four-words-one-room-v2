import re

# Read the candidates
with open('candidates.txt', 'r') as f:
    lines = [line.strip() for line in f if line.strip()]

# Count words in each line (simple split on whitespace)
four_word_lines = []
other_lines = []

for line in lines:
    words = line.split()
    if len(words) == 4:
        four_word_lines.append(line)
    else:
        other_lines.append((line, len(words)))

print(f"Total lines: {len(lines)}")
print(f"Exactly 4-word lines: {len(four_word_lines)}")
print(f"Other lines: {len(other_lines)}")

print("\n--- 4-word lines ---")
for line in four_word_lines[:30]:
    print(f"  {line}")

print("\n--- Other lines (word count) ---")
for line, count in other_lines[:20]:
    print(f"  {line} ({count} words)")

# Check for duplicate words patterns
print("\n--- Checking for variety ---")
unique_lines = set(four_word_lines)
print(f"Unique 4-word lines: {len(unique_lines)}")