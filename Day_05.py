from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_05.txt"
with data_file.open() as file:
    data = file.read().strip().splitlines()

ranges = []
ids = []
res_1 = 0
for line in data:
    if '-' in line:
        parts = line.split('-')
        ranges.append((int(parts[0]), int(parts[1])+1))
    elif line != '':
        ids.append(int(line))
    
for r in ranges:
    new_ids = []
    for id in ids:
        if id in range(r[0], r[1]):
            res_1+=1
        else:
            new_ids.append(id)
    ids = new_ids

print('Part 1:', res_1)

ranges.sort()
merged = []
for start, end in ranges:
    if merged and start <= merged[-1][1]:
        merged[-1] = (merged[-1][0], max(merged[-1][1], end))
    else:
        merged.append((start, end))

print('Part 2:', sum([r[1] - r[0] for r in merged]))