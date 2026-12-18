import sys
from collections import deque

# 1. Pálya beolvasása fájlból
with open(sys.argv[1], encoding="utf-8") as f:
    grid = [list(line.strip()) for line in f if line.strip()]

# 2. Start (S) és Cél (E) megkeresése
start = end = None
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch == "S":
            start = (r, c)
        elif ch == "E":
            end = (r, c)

# 3. Szélességi keresés (BFS) - sorban nézi a legközelebbi mezőket
queue = deque([(start, [start])])
visited = {start}
path = None

while queue:
    (r, c), route = queue.popleft()
    if (r, c) == end:
        path = route
        break
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]):
            if grid[nr][nc] != "#" and (nr, nc) not in visited:
                visited.add((nr, nc))
                queue.append(((nr, nc), route + [(nr, nc)]))

# 4. Megoldás kirajzolása '*' karakterrel
if path is None:
    print("Nincs megoldás.")
else:
    for r, c in path:
        if (r, c) not in (start, end):
            grid[r][c] = "*"
    for row in grid:
        print("".join(row))
    print(f"Lépések száma: {len(path) - 1}")
