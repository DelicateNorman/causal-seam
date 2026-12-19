# Cylinder conventions

After conformal transport write
$$
 A=\sqrt{-\Delta_\Sigma+1/3},\qquad P=-\partial_t^2-A^2 .
$$
A cylinder source $f$ in one chart represents the physical source $\Omega^{-3}f$, since $P_g(\Omega^{-1}u)=\Omega^{-3}Pu$ and the volume factor is $\Omega^4$. Accordingly we work throughout with cylinder sources, denoting the corresponding smeared field by $\Phi$. This change is invertible on test functions supported away from $B$. It preserves the equation ideal, local commutator and Hadamard condition; see [Pinamonti, Lemmas 2.1–2.4](https://arxiv.org/abs/0806.0803).

Set $E=G_{\rm ret}-G_{\rm adv}$ on the full cylinder. With
$$
 C(t)=\cos(tA),\qquad L(t)=A^{-1}\sin(tA)
$$
we have
$$
 Ef(t)=-\int L(t-s) f(s)\,ds,\qquad
 T f=\left(\int L(s)f(s)\,ds,-\int C(s)f(s)\,ds\right).
$$
Thus $Tf$ is the time-zero data of $Ef$. In real notation use
$$
 \sigma((u,v),(w,z))=\int_\Sigma (u z-v w)\,d\Sigma .
$$
The sine subtraction formula gives $\int f E k=\sigma(Tf,Tk)$. Our standard commutator is $i\int f E k$ times the unit. In particular if $Tf=0$, the two Green solutions agree and furnish a smooth compact preimage for $f$ under $P$.

For any homogeneous $v$ and smooth time cutoff $\chi$ rising from zero to one in a finite band, $E[P,\chi]v=v$: the retarded and advanced solutions are $\chi v$ and $(\chi-1)v$. Thus all smooth data can be represented in an arbitrarily thin band. These formulas only use the ordinary smooth Cauchy problem on the cylinder.
