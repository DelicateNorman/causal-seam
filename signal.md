# A nonzero trace from one side

Fix $0<x_0<\pi/2$, any sphere coordinate and an open neighborhood $O$ of the point $t=x=x_0$ on future sheet 1. Choose a nonnegative, nonzero real smooth source $q$ compactly supported in that neighborhood, strictly on the side
$$
             0<x<t,\qquad t+x<\pi,\qquad 0<t^2-x^2<1 .
$$
This is always possible. The source need not cover the whole sphere. Put
$$
             F(x)=\int_{S^2}(Eq)(0,x,\sigma)\,d\sigma .
$$
It is smooth and $F(0)>0$.

Indeed the integrated source $q_0(t,x)=\int_{S^2}q(t,x,\sigma)d\sigma$ excites the constant spherical component with squared mass $1/3$. At time zero the first component of $T$ uses $+L(t)$. On the line its convolution kernel at $t>0$ in this mode is
$$
   \frac12\mathbf1_{|x|<t}\,
          J_0\left(\sqrt{(t^2-x^2)/3}\right).
$$
To verify the formula, in null coordinates $u=t-x$, $v=t+x$, the series
$$
            \sum_{k\ge0}\frac{(-uv/12)^k}{(k!)^2}
$$
solves $(4\partial_u\partial_v+1/3)w=0$ and equals one along both characteristics. Multiplication by $\mathbf1_{u,v>0}/2$ gives unit point source at the origin by differentiation (the single-edge terms vanish). Equivalently the kernel has initial position zero and initial velocity a unit delta. Periodizing, only the direct term contributes at $x=0$ for these source points. The alternating series is bounded below by $1-1/12$. Thus integrating against $q_0$ proves strict positivity.
