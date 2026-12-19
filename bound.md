# What positivity requires

Write $B(b)$ now with $b=b(x)$ independent of sphere coordinates. For any state $\omega$ Hadamard on $D$ there is a finite $C_\omega$ with
$$
 \omega(B(b)^2)\le C_\omega\|b\|_{H^{-1/2}(S^1)}^2,\qquad
 \|b\|_{H^{-1/2}}^2=\sum_{k\in\mathbb Z}
                     \frac{|\widehat b(k)|^2}{\sqrt{1+k^2}} . \tag{2}
$$
Use $\widehat b(k)=(2\pi)^{-1}\int b(x)e^{-ikx}dx$. The cylinder ground state gives $\langle b,A^{-1}b\rangle_{L^2(\Sigma)}/2$ by its oscillator covariance and the data $(0,-b)$ on p. 7. This is bounded as claimed since the constant spherical mode has frequency $\sqrt{k^2+1/3}$. The static ground state is Hadamard; see [Sanders, Theorem 5.1](https://arxiv.org/abs/1209.6068).

On the compact past band the difference from this two-point function is smooth. Indeed the difference is symmetric by the common commutator, while the Hadamard wavefront relation is disjoint from its transpose. The band source $-[P,\chi]L(t)b$ on mode $k$ is a bounded multiplier uniformly in $k,t$, because $[P,\chi]=-\chi''-2\chi'\partial_t$. The smooth difference has arbitrarily fast joint Fourier decay in its two circle variables uniformly on the band. Integrating in both times and spheres therefore contributes at most another constant times the squared norm in (2), by Cauchy–Schwarz.

In any positive extension $\widetilde\omega$ including $Q$, positivity on linear combinations of $B$ and $Q$ forces
$$
 |\widetilde\omega([B(b),Q])|
     \le 2\sqrt{C_\omega\widetilde\omega(Q^2)}\ \|b\|_{H^{-1/2}} .
 \tag{3}
$$
This uses no mixed wavefront assumption.
