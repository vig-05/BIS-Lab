"""
1. Genetic Algorithm (GA)
Problem : Maximize f(x) = -x^2 + 10x,  x in [0, 10]   (maximum at x = 5, f = 25)
Encoding: binary chromosome, decoded to a real number in [0, 10]
"""
import random

random.seed(42)

# ---------- Step 1: objective function ----------
def f(x):
    return -x ** 2 + 10 * x

# ---------- Step 2: parameters ----------
POP_SIZE = 30
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.02
GENERATIONS = 50
N_BITS = 16
X_MIN, X_MAX = 0, 10

# decode binary chromosome -> real number
def decode(chrom):
    dec = int("".join(map(str, chrom)), 2)
    return X_MIN + dec * (X_MAX - X_MIN) / (2 ** N_BITS - 1)

# ---------- Step 3: initial population ----------
def create_individual():
    return [random.randint(0, 1) for _ in range(N_BITS)]

population = [create_individual() for _ in range(POP_SIZE)]

# ---------- Step 4: fitness ----------
def fitness(chrom):
    return f(decode(chrom))

# ---------- Step 5: selection (roulette wheel) ----------
def select(pop, fits):
    total = sum(fits)
    pick = random.uniform(0, total)
    current = 0
    for ind, fit in zip(pop, fits):
        current += fit
        if current >= pick:
            return ind
    return pop[-1]

# ---------- Step 6: crossover (single point) ----------
def crossover(p1, p2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, N_BITS - 1)
        return p1[:point] + p2[point:], p2[:point] + p1[point:]
    return p1[:], p2[:]

# ---------- Step 7: mutation (bit flip) ----------
def mutate(chrom):
    return [1 - g if random.random() < MUTATION_RATE else g for g in chrom]

# ---------- Step 8: iterate ----------
best_chrom = max(population, key=fitness)
best_fit = fitness(best_chrom)

for gen in range(1, GENERATIONS + 1):
    fits = [fitness(ind) for ind in population]

    gen_best = max(population, key=fitness)
    if fitness(gen_best) > best_fit:
        best_chrom, best_fit = gen_best[:], fitness(gen_best)

    new_pop = [best_chrom[:]]  # elitism: keep the best
    while len(new_pop) < POP_SIZE:
        p1 = select(population, fits)
        p2 = select(population, fits)
        c1, c2 = crossover(p1, p2)
        new_pop.append(mutate(c1))
        if len(new_pop) < POP_SIZE:
            new_pop.append(mutate(c2))
    population = new_pop

    if gen % 10 == 0 or gen == 1:
        print(f"Generation {gen:3d} | Best x = {decode(best_chrom):.5f} | f(x) = {best_fit:.5f}")

# ---------- Step 9: output ----------
print("\n===== Genetic Algorithm Result =====")
print(f"Best x    : {decode(best_chrom):.5f}")
print(f"Best f(x) : {best_fit:.5f}")
print("Expected  : x = 5, f(x) = 25")
