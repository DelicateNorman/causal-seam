"""Algebraic sign, mass, seam and locality checks."""

import sympy as S

t, w, b, s = S.symbols("t w b s", positive=True)
c = S.Function("c")(t)
L = S.sin(w * t) / w
# B is minus the source [P,c] L. Pair against cos and sin/w.
for a in [S.cos(w * t), L]:
    W = a * L.diff(t) - a.diff(t) * L
    assert S.trigsimp(W - a.subs(t, 0)) == 0
    target = (c.diff(t) * a * L + c * a.subs(t, 0)).diff(t)
    for k in [1, 2, 3]:
        e = a * (c.diff(t, 2) * L + k * c.diff(t) * L.diff(t)) - target
        assert (S.trigsimp(S.expand(e)) == 0) == (k == 2)
# Sigma(T delta_t, T delta_s) and sign in the time-zero pairing.
T = lambda r: S.Matrix([S.sin(w * r) / w, -S.cos(w * r)])
J = S.Matrix([[0, 1], [-1, 0]])
assert S.trigsimp((T(t).T * J * T(s))[0] + S.sin(w * (t - s)) / w) == 0
assert (S.Matrix([[0, -b]]) * J * T(s))[0] == b * S.sin(w * s) / w
print("retarded-minus-advanced sign and B smearing: coefficient 2 only")
# Check that sheet permutations act on both data entries at each point.
K = S.diag(J, J)
I = S.eye(4)
R = I.extract([2, 3, 0, 1], range(4))
assert R.T * K * R == K and R**2 == I
for wrong in [[2, 1, 0, 3], [0, 3, 2, 1]]:
    M = I.extract(wrong, range(4))
    assert M.T * K * M != K
for M in (I, R):
    assert (M.T * K * M)[:2, 2:] == S.zeros(2)
    assert (K * M)[1, 2] == (-1 if M == R else 0)
assert (
    S.Matrix.vstack(S.eye(2), S.eye(2)) * J * S.Matrix.hstack(S.eye(2), S.eye(2)) != K
)
print("sheet symplecticity and cross commutator controls passed")
