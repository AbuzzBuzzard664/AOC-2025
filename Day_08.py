from pathlib import Path

data_file = Path(__file__).resolve().parent / "inputs/Day_08.txt"
with data_file.open() as file:
    data = file.read().strip().splitlines()

def get_distance_sq(a, b):
    x1, y1, z1 = a
    x2, y2, z2 = b
    return (x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2

junctions = []
for line in data:
    parts = line.split(',')
    int_parts = []
    for part in parts:
        int_parts.append(int(part))
    junctions.append(tuple(int_parts))

n = len(junctions)
distances = []
for i in range(n-1):
    for j in range(i+1, n):
        distance = get_distance_sq(junctions[i], junctions[j])
        distances.append((distance, i, j))

distances.sort()

def find (i):
    global parent
    if parent[i] == i:
        return i
    parent[i] = find(parent[i])
    return parent[i]

def union(i, j):
    global parent, size
    i_root = find(i)
    j_root = find(j)

    if i_root != j_root:
        if size[i_root] < size[j_root]:
            i_root, j_root = j_root, i_root
        parent[j_root] = i_root
        size[i_root] += size[j_root]
        return True
    return False

parent = list(range(n))
size = [1] * n


connections_made = 0
idx = 0
while connections_made < 1000 and idx < len(distances):
    _, i, j = distances[idx]
    idx += 1
    union(i, j)
    connections_made += 1

circuit_sizes = []
for i in range(n):
    if parent[i] == i:
        circuit_sizes.append(size[i])

circuit_sizes.sort()

res_1 = 1
if len(circuit_sizes) >= 3:
    res_1 = circuit_sizes[-1] * circuit_sizes[-2] * circuit_sizes[-3]

print('Part 1:', res_1)

parent = list(range(n))
size = [1] * n
success_merges = 0
last = None

for _, i, j in distances:
    if union(i, j):
        success_merges += 1
        last = (i, j)
        if success_merges == n-1:
            break

if last:
    i,j = last
    x1 = junctions[i][0]
    x2 = junctions[j][0]
    res_2 = x1 * x2
    print('Part 2:', res_2)