"""
5. Grey Wolf Optimizer (GWO)
Problem : Minimize the Sphere function f(x, y) = x^2 + y^2,  x, y in [-10, 10]
          (minimum at (0, 0), f = 0)
"""
import random

random.seed(42)

# ---------- Step 1: objective function ----------
def f(pos):
    return sum(x ** 2 for x in pos)

# ---------- Step 2: parameters ----------
N_WOLVES = 30
DIM = 2
ITERATIONS = 100
LOW, HIGH = -10, 10

# ---------- Step 3: initialize wolves ----------
wolves = [[random.uniform(LOW, HIGH) for _ in range(DIM)] for _ in range(N_WOLVES)]

# ---------- Step 6: iterate ----------
for t in range(1, ITERATIONS + 1):

    # ---------- Step 4: evaluate fitness, pick alpha, beta, delta ----------
    wolves.sort(key=f)
    alpha, beta, delta = wolves[0][:], wolves[1][:], wolves[2][:]

    # control parameter a decreases linearly from 2 to 0
    a = 2 - 2 * (t / ITERATIONS)

    # ---------- Step 5: update positions ----------
    for i in range(N_WOLVES):
        new_pos = []
        for d in range(DIM):
            candidates = []
            for leader in (alpha, beta, delta):
                r1, r2 = random.random(), random.random()
                A = 2 * a * r1 - a
                C = 2 * r2
                D = abs(C * leader[d] - wolves[i][d])
                candidates.append(leader[d] - A * D)
            x = sum(candidates) / 3                      # average of the three
            new_pos.append(max(LOW, min(HIGH, x)))
        wolves[i] = new_pos

    if t % 10 == 0 or t == 1:
        print(f"Iteration {t:3d} | Alpha = ({alpha[0]:.6f}, {alpha[1]:.6f}) | f = {f(alpha):.10f}")

# ---------- Step 7: output ----------
wolves.sort(key=f)
alpha = wolves[0]
print("\n===== GWO Result =====")
print(f"Alpha position : ({alpha[0]:.6f}, {alpha[1]:.6f})")
print(f"Best f(x)      : {f(alpha):.10f}")
print("Expected       : (0, 0), f = 0")
