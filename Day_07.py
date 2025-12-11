from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_07.txt"
with data_file.open() as file:
    data = file.read().strip().splitlines()
    data = [list(line) for line in data]

cache = set()
def move_down_1(x, y):
    if not within_bounds(x, y):
        return 0

    if (x, y) in cache:
        return 0

    cache.add((x, y))
    if data[y][x] == '^':
        ans = 1
        ans += move_down_1(x-1, y) + move_down_1(x+1, y)
        return ans
    else:
        data[y][x] = '|'
        return move_down_1(x, y+1)

def within_bounds(x, y):
    return -1 < x and x < len(data[0]) and -1 < y and y < len(data)

start_x = data[0].index('S')
res_1 = move_down_1(start_x, 0)
print('Part 1:', res_1)

def count_paths(x, y):
    if not within_bounds(x, y):
        return 0

    if y == len(data) - 1:
        return 1

    if (x, y) in memo:
        return memo[(x, y)]

    count = 0
    if data[y][x] == '^':
        count += count_paths(x - 1, y)
        count += count_paths(x + 1, y)
    else:
        count += count_paths(x, y + 1)
    memo[(x, y)] = count
    return count

memo = {}
res_2 = count_paths(start_x, 0)
print('Part 2:', res_2)
