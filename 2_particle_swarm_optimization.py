"""
2. Particle Swarm Optimization (PSO)
Problem : Minimize the Sphere function f(x, y) = x^2 + y^2,  x, y in [-10, 10]
          (minimum at (0, 0), f = 0)
"""
import random

random.seed(42)

# ---------- Step 1: objective function ----------
def f(pos):
    return sum(x ** 2 for x in pos)

# ---------- Step 2: parameters ----------
N_PARTICLES = 30
DIM = 2
W = 0.7        # inertia weight
C1 = 1.5       # cognitive coefficient
C2 = 1.5       # social coefficient
ITERATIONS = 100
LOW, HIGH = -10, 10

# ---------- Step 3: initialize particles ----------
positions = [[random.uniform(LOW, HIGH) for _ in range(DIM)] for _ in range(N_PARTICLES)]
velocities = [[random.uniform(-1, 1) for _ in range(DIM)] for _ in range(N_PARTICLES)]

# ---------- Step 4: evaluate fitness, set pbest and gbest ----------
pbest = [p[:] for p in positions]
pbest_val = [f(p) for p in positions]
g_index = pbest_val.index(min(pbest_val))
gbest = pbest[g_index][:]
gbest_val = pbest_val[g_index]

# ---------- Step 5 & 6: update velocity and position, iterate ----------
for it in range(1, ITERATIONS + 1):
    for i in range(N_PARTICLES):
        for d in range(DIM):
            r1, r2 = random.random(), random.random()
            velocities[i][d] = (W * velocities[i][d]
                                + C1 * r1 * (pbest[i][d] - positions[i][d])
                                + C2 * r2 * (gbest[d] - positions[i][d]))
            positions[i][d] += velocities[i][d]
            positions[i][d] = max(LOW, min(HIGH, positions[i][d]))  # keep inside bounds

        value = f(positions[i])
        if value < pbest_val[i]:
            pbest[i], pbest_val[i] = positions[i][:], value
            if value < gbest_val:
                gbest, gbest_val = positions[i][:], value

    if it % 10 == 0 or it == 1:
        print(f"Iteration {it:3d} | gbest = ({gbest[0]:.6f}, {gbest[1]:.6f}) | f = {gbest_val:.10f}")

# ---------- Step 7: output ----------
print("\n===== PSO Result =====")
print(f"Best position : ({gbest[0]:.6f}, {gbest[1]:.6f})")
print(f"Best f(x)     : {gbest_val:.10f}")
print("Expected      : (0, 0), f = 0")
