# The geometry used here

Use the cylinder $N=\mathbb R_t\times\Sigma$, $\Sigma=S^1_x\times S^2$, circle length $2\pi$ and unit sphere, with metric
$$
      h=-dt^2+dx^2+d\sigma^2.
$$
Remove $B=\{t=0,\ x=0\text{ or }\pi\}$. For both open time halves take two sheets, labeled 0 and 1. At time zero continue a past label by
$$
 \tau_x(j)=
 \begin{cases}
  1-j & x\in I=(0,\pi),\\
  j & x\in J=(\pi,2\pi).
 \end{cases}
$$
This gives the connected double cover $p:M\to N\setminus B$. With pullbacks understood let
$$
 g=\Omega^2h,\qquad \Omega=\frac{t^2+\sin^2 x}{(1+t^2)^2}.
$$
Take the slice $S=\{t=-1\}$ on past sheet 0.

As in [#2491, §§1–3](https://github.com/bochencs/pc5841-hadamard-extension-cauchy-horizon/blob/069afa5568756d7558bd028a86723587e0c75bd1/PROOF.md), $D$ projects one-to-one to the open past set
$$
          U=\{t<d(x)\},\qquad d(x)=\operatorname{dist}(x,\{0,\pi\}).
$$
Use past 0 and the corresponding continuation $\tau_x(0)$. Indeed the spatial speed is at most one. For $0<t<d(x)$ every past path through time zero reaches the same arc, and an inextendible past path must cross it. At $t\ge d(x)>0$ a backward path can end at a deleted sphere, including a null path at equality. The same exclusion holds at $x=0,\pi$ for all positive times. On the opposite section a vertical path misses $S$. This gives the claimed domain and the horizon segment on p. 1.
