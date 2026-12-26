#!/usr/bin/env python3
"""Effective vacancy diffusivity on the halide sublattice of a cubic ABX3 perovskite with dilute random dopants.

A bounding model, not a prediction: it asks how much a FIRST-SHELL dopant-vacancy energy E_b (positive = repulsion,
negative = attraction) can change the long-range diffusivity of a single vacancy at dopant fraction x, under three
assumptions about the saddle-point energies, which are not known.

Lattice: B sites on a simple cubic lattice (L^3 cells, periodic, a = 1); X sites at the mid-points of B-B bonds (3 per
cell); a vacancy hops between nearest-neighbour X sites (8 neighbours at a/sqrt(2), the X sites that share a B).
Dopants (random, independent, fraction x of their own sublattice):
  B : on B sites; first shell of an X site = its 2 B neighbours
  A : on A sites; first shell = its 4 A neighbours
  X : on X sites; first shell = its 8 nearest X neighbours (the dopant site itself is treated as an ordinary site)
Site energy of the vacancy: E_i = n_i * E_b, n_i = number of dopants in the first shell of site i (additive).
Saddle energy of the hop i<->j, relative to the undoped saddle (detailed balance holds in each):
  trap  : 0                      (site energy only; the classical random-trap model)
  kra   : (E_i + E_j) / 2        (kinetically resolved barrier: the saddle follows the mean of its end points)
  max   : max(E_i, E_j)          (the saddle follows the higher end point: entering a raised site costs its energy)
Result: D/D0 = G / <exp(-E_i/kT)>, where G is the conductance of the periodic network with bond conductances
exp(-S_ij/kT) relative to the undoped network. G is obtained exactly for each periodic sample from the cell problem
L chi = b (variational formula for reversible Markov chains); D is averaged over the three axes and over samples.
"""
import itertools, json, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

def build(L):
    N = 3 * L**3
    idx = lambda i, j, k, a: (((i % L) * L + (j % L)) * L + (k % L)) * 3 + a
    e = np.eye(3, dtype=int)
    I, J, D = [], [], []
    Bn = np.zeros((N, 2), int); An = np.zeros((N, 4), int)
    bid = lambda r: ((r[0] % L) * L + (r[1] % L)) * L + (r[2] % L)
    for i, j, k in itertools.product(range(L), repeat=3):
        r = np.array([i, j, k])
        for a in range(3):
            s = idx(i, j, k, a)
            Bn[s] = [bid(r), bid(r + e[a])]
            b, g = [c for c in range(3) if c != a]
            An[s] = [bid(r - sb * e[b] - sg * e[g]) for sb in (0, 1) for sg in (0, 1)]
            for base, sign in ((r, -1), (r + e[a], +1)):
                for bb in (b, g):
                    for rr, sgn in ((base, +1), (base - e[bb], -1)):
                        I.append(s); J.append(idx(rr[0], rr[1], rr[2], bb))
                        d = np.zeros(3); d[a] = sign * 0.5; d[bb] = sgn * 0.5
                        D.append(d)
    I, J, D = np.array(I), np.array(J), np.array(D)
    assert len(I) == 8 * N and np.allclose((D**2).sum(1), 0.5)
    return N, I, J, D, Bn, An

def site_energy(kind, x, Eb, N, L, I, J, Bn, An, rng, rule='additive'):
    """Exactly round(x * n_sublattice) dopants per sample (no sample without dopants).
    rule 'additive': E_i = n_i * Eb; 'saturating': E_i = Eb for n_i >= 1."""
    nsub = N if kind == 'X' else L**3
    k = int(round(x * nsub)); assert k >= 1
    dop = np.zeros(nsub, bool); dop[rng.choice(nsub, k, replace=False)] = True
    if kind == 'B':
        n = dop[Bn].sum(1)
    elif kind == 'A':
        n = dop[An].sum(1)
    else:
        n = np.bincount(I, weights=dop[J].astype(float), minlength=N)
    E = n * Eb if rule == 'additive' else (n > 0) * float(Eb)
    return E, n

def deff(E, model, kT, N, I, J, D, delta=0.0, n=None):
    """Returns (G, Z): G = network conductance relative to the undoped lattice, Z = <exp(-E/kT)>; D/D0 = G / Z.
    delta: extra saddle energy on every hop with at least one end in a first shell (needs n)."""
    Ei, Ej = E[I], E[J]
    S = {'trap': 0 * Ei, 'kra': 0.5 * (Ei + Ej), 'max': np.maximum(Ei, Ej)}[model]
    if delta:
        S = S + delta * ((n[I] > 0) | (n[J] > 0))
    c = np.exp(-S / kT)
    Lap = sp.coo_matrix((-c, (I, J)), shape=(N, N)).tocsr()
    Lap = Lap + sp.diags(np.asarray(-Lap.sum(1)).ravel())
    Z = np.exp(-E / kT).mean()
    keep = np.arange(1, N)
    lu = splu(Lap[keep][:, keep].tocsc(), permc_spec='MMD_AT_PLUS_A')
    out = []
    for ax in range(3):
        g = D[:, ax]
        b = np.bincount(I, weights=c * g, minlength=N)
        chi = np.zeros(N); chi[1:] = lu.solve(b[1:])
        assert np.abs(Lap @ chi - b).max() < 1e-8 * max(1.0, np.abs(b).max()), 'residual'
        out.append(0.5 * np.sum(c * (g + chi[J] - chi[I])**2) / N / (2.0 / 3.0))
    return float(np.mean(out)), float(Z)

