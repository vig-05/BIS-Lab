"""
4. Cuckoo Search (CS)
Problem : Minimize the Sphere function f(x, y) = x^2 + y^2,  x, y in [-10, 10]
          (minimum at (0, 0), f = 0)
"""
import math
import random

random.seed(42)

# ---------- Step 1: objective function ----------
def f(pos):
    return sum(x ** 2 for x in pos)

# ---------- Step 2: parameters ----------
N_NESTS = 25
DIM = 2
PA = 0.25          # probability of discovery (fraction of nests abandoned)
ALPHA = 0.01       # step size
BETA = 1.5         # Levy exponent
ITERATIONS = 100
LOW, HIGH = -10, 10

def clip(x):
    return max(LOW, min(HIGH, x))

# Levy flight step (Mantegna's algorithm)
def levy():
    sigma = (math.gamma(1 + BETA) * math.sin(math.pi * BETA / 2) /
             (math.gamma((1 + BETA) / 2) * BETA * 2 ** ((BETA - 1) / 2))) ** (1 / BETA)
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / abs(v) ** (1 / BETA)

# ---------- Step 3: initialize nests ----------
nests = [[random.uniform(LOW, HIGH) for _ in range(DIM)] for _ in range(N_NESTS)]

# ---------- Step 4: evaluate fitness ----------
fit = [f(n) for n in nests]
best_i = fit.index(min(fit))
best, best_val = nests[best_i][:], fit[best_i]

# ---------- Step 7: iterate ----------
for it in range(1, ITERATIONS + 1):

    # ---------- Step 5: new solutions via Levy flight ----------
    for i in range(N_NESTS):
        new = [clip(nests[i][d] + ALPHA * levy() * (nests[i][d] - best[d]) + ALPHA * levy())
               for d in range(DIM)]
        j = random.randrange(N_NESTS)           # compare with a random nest
        new_val = f(new)
        if new_val < fit[j]:
            nests[j], fit[j] = new, new_val

    # ---------- Step 6: abandon a fraction PA of the worst nests ----------
    order = sorted(range(N_NESTS), key=lambda k: fit[k], reverse=True)   # worst first
    n_abandon = int(PA * N_NESTS)
    for k in order[:n_abandon]:
        nests[k] = [random.uniform(LOW, HIGH) for _ in range(DIM)]
        fit[k] = f(nests[k])

    # track best
    i_best = fit.index(min(fit))
    if fit[i_best] < best_val:
        best, best_val = nests[i_best][:], fit[i_best]

    if it % 10 == 0 or it == 1:
        print(f"Iteration {it:3d} | Best = ({best[0]:.6f}, {best[1]:.6f}) | f = {best_val:.10f}")

# ---------- Step 8: output ----------
print("\n===== Cuckoo Search Result =====")
print(f"Best position : ({best[0]:.6f}, {best[1]:.6f})")
print(f"Best f(x)     : {best_val:.10f}")
print("Expected      : (0, 0), f = 0")
