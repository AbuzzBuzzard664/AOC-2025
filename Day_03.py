from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_03.txt"
with data_file.open() as file:
    data = file.read().strip().splitlines()

res_1 = 0
for line in data:
    first_num = 0
    idx = 0
    for i, char in enumerate(line):
        if int(char) > first_num and i != len(line)-1:
            first_num = int(char)
            idx = i
    second_num = 0
    line_2 = line[(idx+1):]
    for char in line_2:
        if int(char) > second_num:
            second_num = int(char)
    res_1 += first_num * 10 + second_num

print('part 1:', res_1)

res_2 = 0
for line in data:
    number = ''
    temp_line = line
    for i in range(12, 0, -1):
        if not temp_line:
            break
        size = min(i, len(temp_line))
        temp_num = 0 
        for j in range(len(temp_line) - size + 1): 
            if int(temp_line[j]) > temp_num:
                temp_num = int(temp_line[j])
                idx = j
        number += str(temp_num)
        temp_line = temp_line[idx + 1:]
    res_2 += int(number)

print('part 2:', res_2)