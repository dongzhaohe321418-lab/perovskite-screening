"""Outer-shell barrier sensitivity in the archived cubic vacancy network at 300 K."""
import csv
import itertools
import sys
from pathlib import Path

import numpy as np

folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parent / "transport-review"))
from network import lattice, solve


def second_shell(L, starts, ends, first_neighbours):
    # A halide of axis a is at cell origin + 0.5 e_a in B-lattice units.
    origins = np.array(np.unravel_index(starts // 3, (L,) * 3)).T
    origins_end = np.array(np.unravel_index(ends // 3, (L,) * 3)).T
    half = origins * 2 + np.eye(3, dtype=int)[starts % 3]
    half_end = origins_end * 2 + np.eye(3, dtype=int)[ends % 3]
    candidates = []
    for offset in itertools.product(range(-1, 3), repeat=3):
        coords = (origins + offset) % L
        d0 = (2 * coords - half + L) % (2 * L) - L
        d1 = (2 * coords - half_end + L) % (2 * L) - L
        distance_sq = np.minimum((d0*d0).sum(axis=1), (d1*d1).sum(axis=1))
        ids = np.ravel_multi_index(coords.T, (L,) * 3)
        candidates.append(np.where(distance_sq == 5, ids, -1))
    shells = np.sort(np.column_stack(candidates), axis=1)
    counts = (shells >= 0).sum(axis=1)
    assert counts.min() == counts.max()
    shells = shells[:, -counts[0]:]
    assert np.all(np.diff(shells,axis=1) > 0)
    for endpoints in (starts, ends):
        for neighbour in first_neighbours[endpoints].T:
            assert not np.any(shells == neighbour[:, None])
    order = np.lexsort((ends, starts))
    reverse = np.lexsort((starts, ends))
    assert np.array_equal(shells[order], shells[reverse])
    return shells


with (folder / 'samples.csv').open('w', newline='') as stream:
    writer = csv.writer(stream)
    writer.writerow(['L','nominal_x','actual_x','seed','delta_meV','eligible_edge_fraction','S2_candidates','D_over_D0'])
    for L, seeds in [(8, 8), (10, 4)]:
        i, j, dr, _, near = lattice(L)
        shells = second_shell(L,i,j,near)
        for x in (.01,.05):
            for seed in range(seeds):
                rng = np.random.default_rng([20261201,L,int(100*x),seed])
                dop = np.zeros(L**3,bool)
                dop[rng.choice(L**3,round(x*L**3),replace=False)] = True
                counts = dop[near].sum(axis=1)
                E = .124*counts
                base = np.maximum(E[i],E[j])
                eligible = (counts[i]==0) & (counts[j]==0) & dop[shells].any(axis=1)
                values = []
                for delta in [-10,0,10,25]:
                    D,_ = solve(E,base + eligible*delta/1000,i,j,dr)
                    values.append(D)
                    writer.writerow([L,x,dop.mean(),seed,delta,eligible.mean(),shells.shape[1],D])
                assert np.all(np.diff(values) <= 1e-10)
