"""Check the finite record tradeoffs. Run with Python 3.9+ (standard library)."""

from functools import lru_cache
from math import ceil, exp, expm1, fsum, inf, isclose, lgamma, log, log1p, sqrt

LN2 = log(2)


def root_diagonal(count, overlap):
    if count == 0:
        return 0.0
    return (sqrt(1 + (count - 1) * overlap)
            + (count - 1) * sqrt(1 - overlap)) / count


def conditional_fidelity(n, size):
    q = 2 / (n - 2)
    amplitude = ((size - 1) * root_diagonal(size - 1, q)
                 + (n - size) * root_diagonal(size, q)) / (n - 1)
    return amplitude ** 2


def site_optimum(n, message_count):
    """Return the optimum fidelity and a maximizing partition of the sites."""
    @lru_cache(None)
    def solve(remaining, parts):
        if parts == 1:
            return remaining * conditional_fidelity(n, remaining), (remaining,)
        options = []
        for size in range(1, remaining - parts + 2):
            score, tail = solve(remaining - size, parts - 1)
            options.append((size * conditional_fidelity(n, size) + score,
                            (size,) + tail))
        return max(options)
    score, partition = solve(n, min(n, message_count))
    return score / n, partition


def two_site_xor_fidelity(n):
    q = 2 / (n - 2)
    kdim = n - 1
    amplitude = (root_diagonal(kdim, q*q)
                 + (kdim - 1) * root_diagonal(kdim - 1, q*q)) / kdim
    return amplitude ** 2


def logadd(x, y):
    if x == -inf:
        return y
    if y == -inf:
        return x
    return max(x, y) + log1p(exp(-abs(x - y)))


def binomial_logs(k, p):
    return [lgamma(k + 1) - lgamma(j + 1) - lgamma(k - j + 1)
            + j * log(p) + (k - j) * log1p(-p) for j in range(k + 1)]


def fixed_bits(n, k, fidelity):
    """Bound the least fixed message length in bits for the affine code."""
    assert n > 4 and 0 < fidelity < 1
    a = (n - 4) / (n - 2)
    p = 3 / (n - 1)
    true = binomial_logs(k, p)
    multiplicities = binomial_logs(k, 1 / (n - 1))
    logtails = [0.0] * (k + 1)
    acc = -inf
    for j in range(k, -1, -1):
        acc = logadd(acc, multiplicities[j])
        logtails[j] = acc
    log_cdf = -inf
    log_moment = -inf
    lower = 0.0
    upper = k * log(n) / LN2
    lower_cut, upper_cut = None, None
    for t, log_mass in enumerate(true):
        failure = exp(log_cdf)
        if failure < fidelity:
            value = (2 * log(sqrt(fidelity) - sqrt(failure)) - logtails[t]) / LN2
            if value > lower:
                lower, lower_cut = value, t
        log_cdf = logadd(log_cdf, log_mass)
        log_lambda = t * log(3) + (k - t) * log(a)
        log_moment = logadd(log_moment, log_mass + log_lambda)
        good = min(1.0, exp(log_cdf))
        if good <= fidelity:
            continue
        z = log_moment - 2 * log(good)
        # log(exp(z)-1) without overflow.
        if z <= 0:
            numerator = -inf
        else:
            numerator = log(expm1(z)) if z < 50 else z + log1p(-exp(-z))
        value = (numerator - log(2 * (1 - sqrt(fidelity / good)))) / LN2
        if value < upper:
            upper, upper_cut = value, t
    return ceil(max(0, lower)), ceil(max(0, upper)), lower_cut, upper_cut


def polynomial_prefix(k, jmax, x, y):
    """Exact integer sum of binomial(k,j) x^j y^(k-j) for j <= jmax."""
    term = y ** k
    total = 0
    for j in range(jmax + 1):
        total += term
        term = term * (k - j) * x // ((j + 1) * y)
    return total


def certify_reported_bits(n, k, lower, upper, low_cut, high_cut):
    """Recheck all rounded table endpoints with rational arithmetic."""
    from fractions import Fraction
    goal = Fraction(99, 100)
    dim = n - 1
    denom = dim ** k
    epsilon = Fraction(polynomial_prefix(k, low_cut - 1, 3, dim - 3), denom)
    mult_tail = 1 - Fraction(polynomial_prefix(k, low_cut - 1, 1, dim - 1), denom)
    rank_term = 2 ** (lower - 1) * mult_tail
    gap = goal - rank_term - epsilon
    assert gap > 0 and gap ** 2 > 4 * rank_term * epsilon
    good = Fraction(polynomial_prefix(k, high_cut, 3, dim - 3), denom)
    moment = Fraction(polynomial_prefix(k, high_cut, 9*(dim - 1), (dim - 3)**2),
                      (dim * (dim - 1)) ** k)
    factor = 1 - (moment / (good * good) - 1) / (2 ** (upper + 1))
    assert factor > 0 and good * factor ** 2 >= goal


def direct_matrix_check():
    # Compare trace formula with the weighted success formula for every labelled
    # one-array bin at n=8, using only the spectra of its explicitly formed blocks.
    from itertools import combinations
    n = 8
    q = 2 / (n - 2)
    for size in range(1, n + 1):
        for group in combinations(range(n), size):
            traces = []
            for b in range(n):
                valid = [i for i in group if i != b]
                rows = [[1 if i == j else q for j in valid] for i in valid]
                if not rows:
                    continue
                row_sum = sum(rows[0])
                assert all(isclose(sum(row), row_sum) for row in rows)
                for j in range(1, len(rows)):
                    for i in range(len(rows)):
                        expected = (1 - q) * ((i == 0) - (i == j))
                        assert isclose(rows[i][0] - rows[i][j], expected)
                traces.append(sqrt(row_sum) + (len(rows) - 1) * sqrt(1 - q))
            from_blocks = (fsum(traces) / (size * (n - 1))) ** 2
            assert isclose(from_blocks, conditional_fidelity(n, size))


def main():
    direct_matrix_check()
    known = {1: .8973584234383087, 2: .9402601626065622,
             4: .9754641931493673, 8: 1.0}
    for messages, expected in known.items():
        value, partition = site_optimum(8, messages)
        assert isclose(value, expected, rel_tol=1e-12)
        print(f"one array, n=8, {messages} messages, bins {partition}, F={value:.9f}")
    assert isclose(two_site_xor_fidelity(8), .9868475764246113)
    print(f"two arrays, n=8, 3-bit XOR, F={two_site_xor_fidelity(8):.9f}")
    for n, k, expected in [(8, 32, (17, 28)), (64, 100, (4, 15)),
                           (64, 1000, (47, 59)), (64, 10000, (374, 388))]:
        low, high, t_low, t_high = fixed_bits(n, k, .99)
        assert (low, high) == expected
        certify_reported_bits(n, k, low, high, t_low, t_high)
        print(f"n={n}, k={k}, F>=.99: {low}..{high} bits (cuts {t_low}, {t_high})")


if __name__ == "__main__":
    main()
