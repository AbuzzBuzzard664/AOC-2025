from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_04.txt"
with data_file.open() as file:
    data = file.read().strip().splitlines()

def check_spaces_around(data, x, y):
    num_of_paper = 0
    for i in range(-1, 2, 1):
        for j in range(-1, 2, 1):
            temp_x = x+j
            temp_y = y+i
            if temp_x > len(data[0])-1 or temp_x < 0 or temp_y > len(data)-1 or temp_y < 0:
                continue

            if temp_x == x and temp_y == y:
                continue

            if data[temp_y][temp_x] == '@':
                num_of_paper += 1
    return num_of_paper < 4


res_1 = 0
for y in range(len(data)):
    for x in range(len(data[0])):
        if data[y][x] == '@':
            res_1 += check_spaces_around(data, x, y)

print('part 1:',res_1)

res_2 = 0
rolls_to_remove = [(0, 0)]
while rolls_to_remove:
    rolls_to_remove = []
    for y in range(len(data)):
        for x in range(len(data[0])):
            if data[y][x] == '@':
                if check_spaces_around(data, x, y):
                    res_2 += 1
                    rolls_to_remove.append((x, y))
    for coords in rolls_to_remove:
        x, y = coords
        data[y] = data[y][:x] + '.' + data[y][x+1:]

print('part 2:',res_2)
