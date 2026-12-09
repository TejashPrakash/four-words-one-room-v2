path = r'C:\Make Fun\work\fourwords2\repo\candidates.txt'
with open(path, 'r') as f:
    lines = [l.strip() for l in f if l.strip()]
for line in lines:
    print(f'{line} ({len(line.split())} words)')