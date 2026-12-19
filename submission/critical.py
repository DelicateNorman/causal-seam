"""Critical regularity and positive-semidefinite controls, rational arithmetic."""

from fractions import Fraction as Q
from math import factorial

# An independent Fourier test for the sharp step 1_(0,pi):
# unnormalized sine moments (1-(-1)^j)/j. Use homogeneous Sobolev norms.
for p in [1, 4, 8, 12]:
    N = 2**p
    energy = sum((Q((1 - (-1) ** j) ** 2, j) for j in range(1, N + 1)), Q())
    # each band contributes >= 1, including the singleton
    assert energy >= p
    # on finitely many sine coordinates max L(b)^2/||b||^2 is energy
    cross = sum((2 * Q(1 - (-1) ** j, j) for j in range(1, N + 1, 2)), Q())
    # choose b_j=2 for j odd, 0 otherwise
    norm2 = sum((Q(4, j) for j in range(1, N + 1, 2)), Q())
    assert cross**2 == energy * norm2
    # vanishing jump if the two sides agree
    assert all(Q(1 - (-1) ** j, j) + Q((-1) ** j - 1, j) == 0 for j in range(1, N + 1))
    print("step cutoff", N, "squared cost", round(float(energy), 8))
# Check the envelope summed over ALL l>=0, with an exact geometric tail.
for start in [0, 2, 17]:
    for n in [1, 2, 4, 16, 64, 128]:

        def row(l):
            return sum(Q(1, 2 ** abs(l - j)) for j in range(start, start + n))

        end = start + n - 1
        actual = sum(row(l) ** 2 for l in range(end + 1)) + row(end) ** 2 / 3
        assert actual < 9 * n
print("18 full band sums including infinite tails passed")
# For a hypothetical state with second moment cost <=D*N and future variance <=V,
# the 2x2 Gram determinant is <=D*N*V - (N*f/4)^2, f a positive trace.
for D, V, f in [(1, 1, 1), (Q(7, 8), Q(53, 9), Q(1, 32)), (21, 0, 9)]:
    bound = Q(16) * D * V / (f * f)
    n = int(bound) + 1
    assert D * V * n - Q(n * n, 16) * f**2 < 0
    if n > 1:
        assert D * V * (n - 1) - Q((n - 1) ** 2, 16) * f**2 >= 0
print("strict positivity break checked including equality and V=0")
# PDE recurrence and bounds for the constant spherical mode on the light cone.
a = [Q((-1) ** j, 12**j * factorial(j) ** 2) for j in range(65)]
for j in range(64):
    assert 4 * (j + 1) ** 2 * a[j + 1] + a[j] / 3 == 0
    assert 4 * (j + 1) ** 2 * a[j + 1] + a[j] / 6 != 0
for r in [Q(k, 32) for k in range(33)]:
    seq = [a[j] * r**j for j in range(65)]
    assert Q(11, 12) <= sum(seq[:-1]) <= sum(seq) <= 1
print("Bessel PDE through degree 63 and alternating bounds, wrong mass rejected")
