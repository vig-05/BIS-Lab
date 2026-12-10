# BIS-LAB

Bio-Inspired Systems lab programs in Python (standard library only, no extra packages).
Each program uses a fixed random seed, so the outputs in `outputs/` are reproducible.

| # | Algorithm | Problem | Program | Output |
|---|---|---|---|---|
| 1 | Genetic Algorithm | Maximize f(x) = -x^2 + 10x | `1_genetic_algorithm.py` | `outputs/1_genetic_algorithm_output.txt` |
| 2 | Particle Swarm Optimization | Minimize f(x, y) = x^2 + y^2 | `2_particle_swarm_optimization.py` | `outputs/2_particle_swarm_optimization_output.txt` |
| 3 | Ant Colony Optimization | Traveling Salesman Problem (8 cities) | `3_ant_colony_optimization_tsp.py` | `outputs/3_ant_colony_optimization_tsp_output.txt` |
| 4 | Cuckoo Search | Minimize f(x, y) = x^2 + y^2 | `4_cuckoo_search.py` | `outputs/4_cuckoo_search_output.txt` |
| 5 | Grey Wolf Optimizer | Minimize f(x, y) = x^2 + y^2 | `5_grey_wolf_optimizer.py` | `outputs/5_grey_wolf_optimizer_output.txt` |
| 6 | Parallel Cellular Algorithm | Minimize f(x, y) = x^2 + y^2 | `6_parallel_cellular_algorithm.py` | `outputs/6_parallel_cellular_algorithm_output.txt` |
| 7 | Gene Expression Algorithm | Maximize f(x) = -x^2 + 10x | `7_gene_expression_algorithm.py` | `outputs/7_gene_expression_algorithm_output.txt` |

## Results

| Algorithm | Best result | Known optimum |
|---|---|---|
| GA | x = 4.99992, f = 25.00000 | x = 5, f = 25 |
| PSO | (0, 0), f = 0.0000000000 | (0, 0), f = 0 |
| ACO (TSP) | length 29.3089 (A-B-G-H-C-D-E-F-A) | 29.3089 (verified by brute force) |
| Cuckoo Search | f = 0.0000008295 | f = 0 |
| GWO | (0, 0), f = 0.0000000000 | f = 0 |
| Parallel Cellular | f = 0.0000026858 | f = 0 |
| GEA | x = 4.97354, f = 24.99930 | x = 5, f = 25 |

## Run

```
python3 1_genetic_algorithm.py
```

To use a different objective function, edit `f(...)` at the top of any program.
