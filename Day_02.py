from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_02.txt"
with data_file.open() as file:
    data = file.read().strip().split(',')


res_1 = 0
res_2 = 0
for line in data:
    print(line, end = ': ')
    first, last = line.split('-')
    first = int(first)
    last = int(last)
    repeating_numbers_1 = []
    repeating_numbers_2 = []
    for i in range(first, last + 1):
        length = len(str(i))
        if length % 2 == 0:
            first_part = int(i // (10 ** (length//2)))
            last_part = int(i % (10 ** (length//2)))
            if first_part == last_part:
                repeating_numbers_1.append(i)
        for j in range(1, length):
            if length % j == 0:
                s = str(i)
                parts = [s[k:k+j] for k in range(0, length, j)]
                if len(set(parts)) == 1:
                   if i not in repeating_numbers_2:
                        repeating_numbers_2.append(i)
    print(sum(repeating_numbers_1))
    res_1 += sum(repeating_numbers_1)
    res_2 += sum(repeating_numbers_2)

print('part 1:', res_1)
print('part 2:', res_2)