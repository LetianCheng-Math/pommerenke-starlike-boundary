"""Finite exact checks for equations (3) and (5). Standard Python only.

Test the simplified kernel, not the analytic limit. The bounds for replacing
the actual kernels by this model are proved separately in the paper.
"""

from collections import Counter
from fractions import Fraction as F
from math import isqrt


def require(test, name):
    if not test:
        raise ArithmeticError(name)


def check_rows(n, inverse_d):
    # Use d = 1/inverse_d so that every B and m is an integer.
    B = [16 * (k + 1) * (1 << (k * inverse_d)) for k in range(n + 1)]
    m = 3 * B[n] // 4
    j = isqrt(n)
    square = j * j == n
    b = F(1, 1 << j)
    theta = F(m, 8 * (m - B[n - 1])) if square else F(0)
    require(0 <= theta <= F(3, 8), "modulation exceeds positivity budget")
    count = 1 << n
    weights = [b * (1 + theta * (2 * (v & 1) - 1)) for v in range(count)]
    require(min(weights) >= b / 2 and max(weights) <= 3 * b / 2, "weights")
    mass = [F(0)]
    for a in weights:
        mass.append(mass[-1] + a)
    constant = b * (m + sum((1 << (n - k - 1)) * B[k] for k in range(n)))
    for i in range(count):
        # m times row i of D applied to the full vector of leaf weights.
        if n <= 6:
            # Direct dense evaluation from common-prefix lengths.
            total = sum(a * (m if v == i else B[n - (i ^ v).bit_length()])
                        for v, a in enumerate(weights))
        else:
            # Sum a row by sibling subtrees, without cancelling sibling signs.
            total = m * weights[i]
            for k in range(n):
                size = 1 << (n - k - 1)
                start = ((i // size) ^ 1) * size
                total += B[k] * (mass[start + size] - mass[start])
        expected = F(2 * (i & 1) - 1, 8 * (1 << j)) if square else F(0)
        require((total - constant) / m == expected, "radial digit mismatch")
    return count


def check_conditional_distribution(depth=16):
    # Enumerate binary words and retain digits in square positions.
    codes = []
    for word in range(1 << depth):
        code = 0
        for j in range(1, isqrt(depth) + 1):
            code = 2 * code + ((word >> (depth - j * j)) & 1)
        codes.append(code)
    groups = 0
    for N in range(depth + 1):
        size = 1 << (depth - N)
        bins = 1 << (isqrt(depth) - isqrt(N))
        for start in range(0, len(codes), size):
            hist = Counter(codes[start:start + size])
            require(len(hist) == bins, "number of remaining codes")
            require(max(hist) - min(hist) + 1 == bins, "consecutive codes")
            require(set(hist.values()) == {size // bins}, "conditional uniformity")
            groups += 1
    return groups


if __name__ == "__main__":
    rows = sum(check_rows(n, inv) for inv in (1, 2, 4) for n in range(1, 13))
    print(f"Exact kernel rows checked: {rows}")
    print(f"Conditional histograms checked: {check_conditional_distribution()}")
