"""Check the compression entropy for maximal two-hole orbit and matching codes.

The rows of the synthesis matrix are unordered triples of holes. Columns encode
(announced loss site, logical matching). Nonzero eigenvalues of its Gram matrix,
divided by the column count, are the maximally mixed post-loss output spectrum.
No recovery fidelity is inferred for a generic matching or generic phases.
"""

from itertools import combinations

import numpy as np


def matching_class(n, edge, kind):
    a, b = edge
    if kind == "affine":
        return (a ^ b) - 1
    # Circle scheduling on Z/(n-1) with the spectator labelled n-1.
    if b == n - 1:
        return a
    return ((a + b) * pow(2, -1, n - 1)) % (n - 1)


def synthesis(n, kind, phased):
    edges = list(combinations(range(n), 2))
    color = {e: matching_class(n, e, kind) for e in edges}
    for i in range(n):
        assert len({c for e, c in color.items() if i in e}) == n - 1
    rng = np.random.default_rng(146721)
    phases = {e: np.exp(2j * np.pi * rng.random()) if phased else 1. for e in edges}
    triples = list(combinations(range(n), 3))
    matrix = np.zeros((len(triples), n * (n-1)), complex)
    for row, triple in enumerate(triples):
        for i in triple:
            edge = tuple(j for j in triple if j != i)
            matrix[row, i * (n-1) + color[edge]] = phases[edge] / np.sqrt((n-2) / 2)
    return matrix


def entropy_function(x):
    ans = np.zeros_like(x, dtype=float)
    positive = x > 1e-13
    ans[positive] = x[positive] * np.log2(x[positive])
    return ans


def check(n, kind, phased):
    matrix = synthesis(n, kind, phased)
    spectrum = np.linalg.eigvalsh(matrix.conj().T @ matrix)
    tol = 1e-10
    low = (n-4) / (n-2)
    expected = np.r_[np.full(n*(n-2), low), np.full(n, 3.)]
    assert abs(spectrum.mean() - 1) < tol
    assert abs(spectrum.var() - 4 / (n-2)) < tol
    assert spectrum.min() > -tol and spectrum.max() <= 3 + tol
    entropy = entropy_function(spectrum).mean()
    affine_bound = entropy_function(expected).mean()
    assert entropy + tol >= affine_bound
    if kind == "affine" and not phased:
        assert np.max(np.abs(spectrum-expected)) < tol
    else:
        assert entropy > affine_bound + 1e-5
    return f"n={n} {kind:7} phased={str(phased):5} min={spectrum.min():.8f} max={spectrum.max():.8f} variance={spectrum.var():.8f} rate={entropy:.9f} excess={entropy-affine_bound:.9f}"


if __name__ == "__main__":
    for n in (8, 16):
        for kind in ("affine", "circle"):
            for phased in (False, True):
                print(check(n, kind, phased))
