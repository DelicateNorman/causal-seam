# Contradiction at the critical exponent

Let $\rho\ge0$ be smooth supported compactly in $(1,2)$ with integral one. Set $w(y)=\rho(y)-\rho(-y)$. On $-\pi<x<\pi$, for a fixed large $j_0$, put
$$
         b_N(x)=\sum_{j=j_0}^{j_0+N-1} 2^j w(2^j x).
$$
Every finite sum avoids the seams. By (1) and p. 8 each summand contributes $\int\rho(y)F(2^{-j}y)dy\ge F(0)/2$ to the commutator divided by $i$, if $j_0$ is large enough. Hence the left side of (3) is at least $NF(0)/2$.

On the other hand $\|b_N\|_{H^{-1/2}}^2\le C N$. Indeed the mean vanishes. On $2^l\le|k|<2^{l+1}$, $l\ge0$, the $j$-th term has Fourier coefficient bounded by $C2^{-|l-j|}$, by zero integral for $l\le j$ and integration by parts for $l>j$. The weights in (2) sum to at most two per such band. Thus the squared norm is bounded by a constant times
$$
             \sum_{l\ge0}\left(\sum_j 2^{-|l-j|}\right)^2
               \le 9N ,
$$
using the selected $j$'s, bounding one factor by three and then summing the other. This contradicts (3) as $N\to\infty$.

### Independent check

By duality (3) would represent the real commutator functional divided by $i$ by an $H^{1/2}$ function. By (1) this function equals $F$ on one arc and zero on the other, almost everywhere. The jump at zero is impossible: the local fractional seminorm bounds below a positive multiple of $\int_0^\epsilon\int_0^\epsilon (x+y)^{-2}\,dx\,dy=\infty$. An extra distribution on the seams cannot repair this, since the representing function is in $L^2$.
