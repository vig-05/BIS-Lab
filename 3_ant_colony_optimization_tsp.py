"""
3. Ant Colony Optimization (ACO) for the Traveling Salesman Problem (TSP)
Problem : Find the shortest route that visits every city once and returns to the start.
"""
import math
import random

random.seed(42)

# ---------- Step 1: cities (name: (x, y)) ----------
cities = {
    "A": (0, 0), "B": (2, 4), "C": (5, 5), "D": (8, 3),
    "E": (7, 0), "F": (4, 1), "G": (1, 6), "H": (6, 8),
}
names = list(cities)
n = len(names)

def dist(a, b):
    (x1, y1), (x2, y2) = cities[a], cities[b]
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

# ---------- Step 2: parameters ----------
N_ANTS = 10
ALPHA = 1.0      # importance of pheromone
BETA = 3.0       # importance of closeness (1 / distance)
RHO = 0.5        # evaporation rate
Q = 100          # pheromone deposit constant
TAU0 = 1.0       # initial pheromone
ITERATIONS = 50

pheromone = {(a, b): TAU0 for a in names for b in names if a != b}

def tour_length(tour):
    return sum(dist(tour[i], tour[(i + 1) % n]) for i in range(n))

# ---------- Step 3: each ant builds a tour ----------
def build_tour():
    current = random.choice(names)
    tour = [current]
    unvisited = [c for c in names if c != current]
    while unvisited:
        weights = [(pheromone[(current, j)] ** ALPHA) * ((1 / dist(current, j)) ** BETA)
                   for j in unvisited]
        total = sum(weights)
        pick, running = random.uniform(0, total), 0
        for j, w in zip(unvisited, weights):
            running += w
            if running >= pick:
                nxt = j
                break
        tour.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    return tour

best_tour, best_len = None, float("inf")

# ---------- Step 5: iterate ----------
for it in range(1, ITERATIONS + 1):
    tours = [build_tour() for _ in range(N_ANTS)]
    lengths = [tour_length(t) for t in tours]

    for t, L in zip(tours, lengths):
        if L < best_len:
            best_tour, best_len = t[:], L

    # ---------- Step 4: update pheromone ----------
    for key in pheromone:                       # evaporation
        pheromone[key] *= (1 - RHO)
    for t, L in zip(tours, lengths):            # deposit (shorter tour = more)
        for i in range(n):
            a, b = t[i], t[(i + 1) % n]
            pheromone[(a, b)] += Q / L
            pheromone[(b, a)] += Q / L

    if it % 10 == 0 or it == 1:
        print(f"Iteration {it:3d} | Best tour length = {best_len:.4f}")

# ---------- Step 6: output ----------
print("\n===== ACO Result =====")
print("Best tour   :", " -> ".join(best_tour + [best_tour[0]]))
print(f"Best length : {best_len:.4f}")
