"""Verify the affine emitted-site maps and coherent receiver from hole occupations.

Run with Python 3 and NumPy. Each measurement branch below is built from a
polar decomposition of the explicitly generated line vectors. No analytic
decoder amplitudes are used when forming the physical output maps.
"""

from itertools import combinations
from math import isclose, log2, sqrt

import numpy as np


def make_jumps(n):
    triples = list(combinations(range(n), 3))
    row_for = {triple: row for row, triple in enumerate(triples)}
    jumps = np.zeros((n, len(triples), n - 1))
    for site in range(n):
        for direction in range(1, n):
            for a in range(n):
                b = a ^ direction
                if a < b and site not in (a, b):
                    triple = tuple(sorted((a, b, site)))
                    jumps[site, row_for[triple], direction - 1] = 1 / sqrt(n // 2 - 1)
    return triples, jumps


def truncated_translation(n, delta):
    shift = np.zeros((n - 1, n - 1))
    for d in range(1, n):
        if d != delta:
            shift[(d ^ delta) - 1, d - 1] = 1
    return shift


def make_decoder(n, triples, jumps):
    # Maps from the physical output to the logical output for each site guess.
    decoder = np.zeros((n, n - 1, len(triples)))
    q = 2 / (n - 2)
    for sector in range(n):
        sites = [site for site in range(n) if site != sector]
        rows = [j for j, (a, b, c) in enumerate(triples) if a ^ b ^ c == sector]
        vectors = np.column_stack([jumps[i, rows, (i ^ sector) - 1] for i in sites])
        gram = vectors.T @ vectors
        assert np.allclose(np.linalg.eigvalsh(gram), [1 - q] * (n - 2) + [3])
        left, singular, right_t = np.linalg.svd(vectors, full_matrices=False)
        support = singular > 1e-9
        reverse_polar = right_t[support, :].T @ left[:, support].T
        for index, site in enumerate(sites):
            decoder[site, (site ^ sector) - 1, rows] = reverse_polar[index, :]
    return decoder


def verify(n):
    identity = np.eye(n - 1)
    triples, jumps = make_jumps(n)
    receiver = make_decoder(n, triples, jumps)
    q = 2 / (n - 2)
    alpha = (sqrt(3) + (n - 2) * sqrt(1 - q)) / (n - 1)
    beta = (sqrt(3) - sqrt(1 - q)) / (n - 1)
    shifts = {i: truncated_translation(n, i) for i in range(1, n)}
    trace_preservation = np.zeros_like(identity)
    fidelity = 0.
    for site in range(n):
        assert np.allclose(jumps[site].T @ jumps[site], identity)
        for guess in range(n):
            if guess != site:
                assert np.allclose(jumps[site].T @ jumps[guess], q * shifts[site ^ guess])
            branch = receiver[guess] @ jumps[site] / sqrt(n)
            expected = alpha * identity if site == guess else beta * shifts[site ^ guess]
            assert np.allclose(sqrt(n) * branch, expected)
            trace_preservation += branch.T @ branch
            fidelity += (np.trace(branch) / (n - 1)) ** 2
    assert np.allclose(trace_preservation, identity)
    assert isclose(fidelity, alpha ** 2)
    # Suppress the 0 log 0 term at n=4.
    tail = 0. if n == 4 else (n - 4) * log2(1 - q)
    rate = (3 * log2(3) + tail) / (n - 1)
    print(f"sites={n} payload={n-1} zero_report_fidelity={fidelity:.12f} bits={rate:.12f}")


if __name__ == "__main__":
    for size in (4, 8, 16):
        verify(size)
