# 05. How much can a dopant slow vacancies by blocking its neighbours?

**Answer (lattice model).** Very little. Even a Pb-site dopant that completely closes the six iodide sites around it slows vacancies by 2 % at 1 % dopant.

| the dopant closes | slowed by, at 1 % | at 5 % | at 10 % |
|---|---|---|---|
| nearest 6 iodides (Pb site) | 2 % | 8 % | 17 % |
| nearest 12 iodides (A site) | 4 % | 21 % | 40 % |
| nearest 30 iodides (Pb site, two shells) | 10 % | 45 % | 78 % |

A repulsion like that of Sr (+124 meV) gives almost the same as closing the first shell completely.

**What it means.** At low doping, blocking alone cannot stabilise the material. A dopant must change the barrier of the whole lattice or the number of vacancies.

**Limits.** Simple cubic lattice, 300 K, dopants placed at random, barriers elsewhere unchanged. It does not cover dopants that collect at grain boundaries.

**Reproduce.** `python blocking_limit.py` writes [`blocking_limit.csv`](blocking_limit.csv) (numpy, scipy).
