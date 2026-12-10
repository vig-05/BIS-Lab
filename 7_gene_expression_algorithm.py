"""
7. Gene Expression Algorithm (GEA)
Problem : Maximize f(x) = -x^2 + 10x,  x in [0, 10]   (maximum at x = 5, f = 25)
Idea    : Like GA, but each chromosome (genotype) is first EXPRESSED (decoded)
          into a solution (phenotype) before fitness is evaluated.
          Chromosome = 3 genes of 6 bits each; the 3 gene values are combined
          (summed) to form x, so the solution is built from several genes.
"""
import random

random.seed(42)

# ---------- Step 1: objective function ----------
def f(x):
    return -x ** 2 + 10 * x

# ---------- Step 2: parameters ----------
POP_SIZE = 30
N_GENES = 3
BITS_PER_GENE = 6
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.02
GENERATIONS = 50
X_MIN, X_MAX = 0, 10
CHROM_LEN = N_GENES * BITS_PER_GENE

# ---------- Step 3: random gene sequences (genotype) ----------
def create_chromosome():
    return [random.randint(0, 1) for _ in range(CHROM_LEN)]

population = [create_chromosome() for _ in range(POP_SIZE)]

# ---------- Step 8: gene expression (genotype -> phenotype) ----------
def express(chrom):
    gene_values = []
    for g in range(N_GENES):
        bits = chrom[g * BITS_PER_GENE:(g + 1) * BITS_PER_GENE]
        gene_values.append(int("".join(map(str, bits)), 2))
    total = sum(gene_values)
    max_total = N_GENES * (2 ** BITS_PER_GENE - 1)
    return X_MIN + total * (X_MAX - X_MIN) / max_total      # scale into [0, 10]

# ---------- Step 4: fitness of the expressed solution ----------
def fitness(chrom):
    return f(express(chrom))

# ---------- Step 5: selection (tournament) ----------
def select(pop):
    a, b = random.sample(pop, 2)
    return a if fitness(a) > fitness(b) else b

# ---------- Step 6: crossover (single point) ----------
def crossover(p1, p2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, CHROM_LEN - 1)
        return p1[:point] + p2[point:], p2[:point] + p1[point:]
    return p1[:], p2[:]

# ---------- Step 7: mutation ----------
def mutate(chrom):
    return [1 - g if random.random() < MUTATION_RATE else g for g in chrom]

# ---------- Step 9: iterate ----------
best_chrom = max(population, key=fitness)
best_fit = fitness(best_chrom)

for gen in range(1, GENERATIONS + 1):
    gen_best = max(population, key=fitness)
    if fitness(gen_best) > best_fit:
        best_chrom, best_fit = gen_best[:], fitness(gen_best)

    new_pop = [best_chrom[:]]                    # elitism
    while len(new_pop) < POP_SIZE:
        c1, c2 = crossover(select(population), select(population))
        new_pop.append(mutate(c1))
        if len(new_pop) < POP_SIZE:
            new_pop.append(mutate(c2))
    population = new_pop

    if gen % 10 == 0 or gen == 1:
        print(f"Generation {gen:3d} | Best x = {express(best_chrom):.5f} | f(x) = {best_fit:.5f}")

# ---------- Step 10: output ----------
print("\n===== Gene Expression Algorithm Result =====")
print("Best chromosome :", "".join(map(str, best_chrom)))
print(f"Expressed x     : {express(best_chrom):.5f}")
print(f"Best f(x)       : {best_fit:.5f}")
print("Expected        : x = 5, f(x) = 25")
