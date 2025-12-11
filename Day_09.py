from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_09.txt"
with data_file.open() as file:
    data = file.read().strip().splitlines()

red_tiles = []
for line in data:
    splits = line.split(',')
    red_tiles.append((int(splits[0]), int(splits[1])))

res_1 = 0
for tile1 in red_tiles:
    for tile2 in red_tiles:
        x1, y1 = tile1
        x2, y2 = tile2
        area = (abs(y2 - y1) + 1) * (abs(x2 - x1) + 1)
        if area > res_1:
            res_1 = area

print('Part 1:', res_1)

max_y = max(y[1] for y in red_tiles)
spans = [None for _ in range(max_y + 2)]
red_tiles.append(red_tiles[0])
for i in range(1, len(red_tiles)):
    x1, y1 = red_tiles[i-1]
    x2, y2 = red_tiles[i]
    y1, y2 = min(y1, y2), max(y1, y2)
    for y in range(y1, y2 + 1):
        x1, x2 = min(x1, x2), max(x1, x2)
        if spans[y] is None:
            spans[y] = (x1, x2)
        else:
            sx1, sx2 = spans[y]
            spans[y] = min(x1, sx1), max(x2, sx2)

def rect_ok(x1, y1, x2, y2):
    if x1 > x2:
        x1,x2 = x2,x1
    if y1 > y2:
        y1,y2 = y2,y1
    for y in range(y1, y2+1):
        sx1, sx2 = spans[y]
        if x1 < sx1 or x1 > sx2 or x2 < sx1 or x2 > sx2:
            return False
    return True

res_2 = 0
for i in range(len(red_tiles)):
    x1,y1 = red_tiles[i]
    for j in range(i+1, len(red_tiles)):
        x2, y2 = red_tiles[j]
        if x1 != x2 and y1 != y2:
            area = (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)
            if area > res_2 and rect_ok(x1, y1, x2, y2):
                res_2 = area

print('Part 2:', res_2)