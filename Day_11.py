from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_11.txt"
with data_file.open() as file:
    data = file.read().strip().splitlines()

connections = {}
for line in data:
    splits = line.split(':')
    connections[splits[0]] = []
    for s in splits[1].strip().split():
        connections[splits[0]].append(s)

res_1 = 0

def traverse(current):
    if 'out' in connections[current]:
        return 1
    else:
        res = 0
        for path in connections[current]:
            res += traverse(path)
        return res

res_1 = traverse('you')

print('Part 1:', res_1)

cache = {}
REQUIRED_NODES = ('fft', 'dac')
def update_state(current_state, node):
    new_state = current_state
    if node == 'fft':
        new_state |= 1  
    elif node == 'dac':
        new_state |= 2 
    return new_state
def traverse_2_memoized(current, state):
    new_state = update_state(state, current)
    memo_key = (current, new_state)
    if memo_key in cache:
        return cache[memo_key]
    if 'out' in connections.get(current, []):
        if new_state == 3:
            return 1
        else:
            return 0

    res = 0
    for next_node in connections.get(current, []):
        res += traverse_2_memoized(next_node, new_state)
    cache[memo_key] = res
    return res

# Start the traversal from 'svr' with initial state 0 (neither required node met)
res_2 = traverse_2_memoized('svr', 0)
print('Part 2:', res_2)