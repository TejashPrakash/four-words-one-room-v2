path = r'C:\Make Fun\work\fourwords2\repo\candidates.txt'
with open(path, 'a') as f:
    lines = [
        "I whispered room quiet",
        "I shouted room echo",
        "I laughed alone room silent",
        "I cried alone room silent",
        "I screamed alone room quiet",
        "I wept alone room quiet",
        "I celebrated alone room silent",
        "I toasted alone room quiet",
        "I thanked alone room silent",
        "I apologized alone room quiet",
        "I excused myself room silent",
        "I excused my mistake room silent",
        "I owned my error room silent",
        "I owned my mistake room silent",
        "I took responsibility room silent",
        "I accepted consequence room silent",
        "I faced the music room silent",
        "I heard the silence room quiet",
        "I felt the silence room quiet",
        "I sensed the silence room quiet",
        "I noticed the silence room quiet",
        "I observed the silence room quiet",
        "I endured the silence room quiet",
    ]
    for line in lines:
        f.write(line + '\n')
    print(f"Appended {len(lines)} lines")