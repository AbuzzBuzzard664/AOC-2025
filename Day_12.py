from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_12.txt"
with data_file.open() as file:
    data = file.read().strip().splitlines()

presents = []
regions = {}
temp = []
for i, line in enumerate(data):
    if '.' or '#' in line:
        temp.append(line)
    elif 'x' in line:
        splits = line.split(': ')
        regions[splits[0]] = map(int, splits[1].split())
    else:
        presents.append(temp)
        temp = []