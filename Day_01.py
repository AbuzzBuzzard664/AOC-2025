from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_01.txt"
print("Opening:", data_file)
with data_file.open() as file:
    data = file.read().strip().splitlines()

current_point = 50
res_1 = 0
res_2 = 0
for rotation in data:
    direction = rotation[0]
    step = int(rotation[1:])
    if direction == 'R':
        for i in range(step):
            current_point += 1
            if current_point == 100:
                current_point = 0
                res_2 += 1

    else:
        for i in range(step):
            current_point -= 1
            if current_point == -1:
                current_point = 99
            elif current_point == 0:
                res_2 += 1
            
    if current_point == 0:
        res_1 += 1
    
print('part 1:', res_1)
print('part 2:', res_2)