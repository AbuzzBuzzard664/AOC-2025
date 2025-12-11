from pathlib import Path
import re
from math import prod

data_file = Path(__file__).resolve().parent / "inputs/Day_06.txt"
with data_file.open() as file:
    data = file.read().rstrip().splitlines()

operands_p1 = []
operations_p1 = []
for i, line in enumerate(data):
    numbers = []
    if i != len(data)-1:
        str_numbers = re.findall(r'\d+', line)
        numbers = [int(num) for num in str_numbers]
        operands_p1.append(numbers)
    else:
        operations_p1 = [s for s in line if s == '*' or s == '+']

res_1 = 0
for i in range(len(operations_p1)):
    current_operands = [op[i] for op in operands_p1 if len(op) > i]
    ans = 0
    if operations_p1[i] == '*':
        ans = prod(current_operands)
    elif operations_p1[i] == '+':
        ans = sum(current_operands)
    res_1 += ans
    
print('Part 1:', res_1)

max_len = max(len(line) for line in data)
padded_data = [line.ljust(max_len) for line in data]
operator_row_index = len(data) - 1

columns = []
for c in range(max_len):
    column = [padded_data[r][c] for r in range(len(padded_data))]
    columns.append(column)

problems_p2 = []
current_problem_columns = []

for col in columns:
    is_separator = all(char == ' ' for char in col)
    
    if is_separator:
        if current_problem_columns:
            problems_p2.append(current_problem_columns)
        current_problem_columns = []
    else:
        current_problem_columns.append(col)

if current_problem_columns:
    problems_p2.append(current_problem_columns)

problems_p2.reverse()

res_2 = 0
for problem_cols in problems_p2:
    operator = ''
    for col in problem_cols:
        char_in_operator_row = col[operator_row_index].strip()
        if char_in_operator_row:
            operator = char_in_operator_row
    
    operands_p2 = []
    for col in problem_cols:
        digits_chars = [col[r].strip() for r in range(operator_row_index) if col[r].strip()]
        
        if digits_chars:
            number_string = ''.join(digits_chars)
            operands_p2.append(int(number_string))
    
    ans = 0
    if operator == '*':
        ans = prod(operands_p2)
    elif operator == '+':
        ans = sum(operands_p2)
    res_2 += ans

print('Part 2:', res_2)