"""Mass-action (Brouwer-type) model of aliovalent doping in an iodide perovskite ABX3.

Concentrations are site fractions per formula unit. Ionic disorder is represented by one
anti-Frenkel pair on the iodide sublattice, V_I(+) and I_i(-), with v*i = K_F(T).
Electronic compensation, cation vacancies and dopant self-compensation are NOT included;
they are alternative compensation channels and are the main structural assumption.

Acceptor A(-) on the Pb site, total c:   A + V <-> (AV)^0,          p = K_AV * a * v
Donor    D(+n), total c:                 D + I <-> (DI)^(n-1),      p = K_DI * d * i
K_AV = (z_AV/3) exp(-E_AV/kT) with z_AV = 6 iodide sites next to one Pb site and 3 iodide sites per formula unit.
"""
import numpy as np
from scipy.optimize import brentq
KB = 8.617333262e-5  # eV/K

def k_assoc(e_assoc_eV, T, z=6, sites_per_fu=3):
    return (z / sites_per_fu) * np.exp(-e_assoc_eV / (KB * T))

def solve_acceptor(c, K_F, K_AV):
    """returns free v, free i, free acceptor a, pairs p."""
    def resid(lnv):
        v = np.exp(lnv); i = K_F / v
        a = c / (1.0 + K_AV * v)
        return v - i - a
    lo, hi = np.log(np.sqrt(K_F)) - 1e-9, np.log(np.sqrt(K_F) + c + 1e-30) + 1e-9
    lnv = brentq(resid, lo, hi, xtol=1e-14, rtol=1e-13)
    v = np.exp(lnv); a = c / (1.0 + K_AV * v)
    return v, K_F / v, a, c - a

def solve_donor(c, n, K_F, K_DI):
    """donor of charge +n; the pair with one I_i(-) has charge n-1. returns v, i, d, p."""
    def resid(lni):
        i = np.exp(lni); v = K_F / i
        d = c / (1.0 + K_DI * i)
        p = c - d
        return i - v - n * d - (n - 1) * p
    lo, hi = np.log(np.sqrt(K_F)) - 1e-9, np.log(np.sqrt(K_F) + n * c + 1e-30) + 1e-9
    lni = brentq(resid, lo, hi, xtol=1e-14, rtol=1e-13)
    i = np.exp(lni); d = c / (1.0 + K_DI * i)
    return K_F / i, i, d, c - d

def frenkel_K(v0_300, T):
    """K_F(T) = exp(-E_F/kT) with unit prefactor, E_F fixed so that sqrt(K_F(300 K)) = v0_300."""
    E_F = -2.0 * KB * 300.0 * np.log(v0_300)
    return np.exp(-E_F / (KB * T)), E_F

def apparent_shift(fun, T=300.0, dT=1.0):
    """-d ln(x)/d(1/kT) by central difference; fun(T) returns a concentration."""
    b1, b2 = 1.0 / (KB * (T - dT)), 1.0 / (KB * (T + dT))
    return -(np.log(fun(T + dT)) - np.log(fun(T - dT))) / (b2 - b1)


def solve_acceptor_sites(c, K_F, E1, E2, T):
    """Acceptor on the Pb site at fraction c (random), compensated by V_I(+) and native disorder.
    Iodide sites per formula unit: 3(1-c)^2 with no acceptor neighbour, 6c(1-c) with one (energy E1), 3c^2 with two (E2).
    One vacancy per site at most (Fermi-Dirac occupation); lam = exp(mu/kT) is the vacancy activity.
    returns dict: v_free (on sites without acceptor neighbour), v1, v2, i."""
    kT = KB * T
    N0, N1, N2 = 3 * (1 - c) ** 2, 6 * c * (1 - c), 3 * c ** 2
    w1, w2 = np.exp(-E1 / kT), np.exp(-E2 / kT)
    def occ(lam):
        return N0 * lam / (1 + lam), N1 * lam * w1 / (1 + lam * w1), N2 * lam * w2 / (1 + lam * w2)
    def resid(lnl):
        lam = np.exp(lnl); v0, v1, v2 = occ(lam)
        return v0 + v1 + v2 - K_F / v0 - c
    lnl = brentq(resid, -80, 0, xtol=1e-13, rtol=1e-12)
    v0, v1, v2 = occ(np.exp(lnl))
    return dict(v_free=v0, v1=v1, v2=v2, i=K_F / v0, fill2=v2 / N2 if N2 else 0.0)
