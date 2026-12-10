"""
6. Parallel Cellular Algorithm
Problem : Minimize the Sphere function f(x, y) = x^2 + y^2,  x, y in [-10, 10]
          (minimum at (0, 0), f = 0)
Idea    : Each cell of a grid holds a solution and updates itself using only its
          neighbors. All cells update at the same time (synchronous / parallel).
"""
import random

random.seed(42)

# ---------- Step 1: objective function ----------
def f(pos):
    return sum(x ** 2 for x in pos)

# ---------- Step 2: parameters ----------
ROWS, COLS = 8, 8          # grid size = 64 cells
DIM = 2
ITERATIONS = 100
LOW, HIGH = -10, 10
# Von Neumann neighborhood (up, down, left, right); grid wraps around (torus)
NEIGHBORS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# ---------- Step 3: initialize every cell with a random solution ----------
grid = [[[random.uniform(LOW, HIGH) for _ in range(DIM)]
         for _ in range(COLS)] for _ in range(ROWS)]

def best_cell(g):
    cells = [c for row in g for c in row]
    return min(cells, key=f)

# ---------- Step 6: iterate ----------
for it in range(1, ITERATIONS + 1):
    # new grid is built from the OLD grid -> all cells update simultaneously
    new_grid = [[None] * COLS for _ in range(ROWS)]

    for r in range(ROWS):
        for c in range(COLS):
            cell = grid[r][c]

            # ---------- Step 4/5: find best neighbor and update ----------
            neighbors = [grid[(r + dr) % ROWS][(c + dc) % COLS] for dr, dc in NEIGHBORS]
            best_nb = min(neighbors, key=f)

            rnd = random.random()
            candidate = [cell[d] + rnd * (best_nb[d] - cell[d]) + random.gauss(0, 0.1)
                         for d in range(DIM)]
            candidate = [max(LOW, min(HIGH, x)) for x in candidate]

            # keep the new state only if it is better
            new_grid[r][c] = candidate if f(candidate) < f(cell) else cell[:]

    grid = new_grid

    if it % 10 == 0 or it == 1:
        b = best_cell(grid)
        print(f"Iteration {it:3d} | Best cell = ({b[0]:.6f}, {b[1]:.6f}) | f = {f(b):.10f}")

# ---------- Step 7: output ----------
b = best_cell(grid)
print("\n===== Parallel Cellular Algorithm Result =====")
print(f"Best cell position : ({b[0]:.6f}, {b[1]:.6f})")
print(f"Best f(x)          : {f(b):.10f}")
print("Expected           : (0, 0), f = 0")
