# GTM012 · §5.4 · Problem (1), (2), (3)'

- **Statement:** [ch05-s04-the-heat-equation-classical-solutions-derivation.tex](../../../../ConvertedLatex%28EN%29/GTM012/chapters/ch05-s04-the-heat-equation-classical-solutions-derivation.tex)
- **Status:** Solved

The opening line gives $[0,2\pi]$ for continuity but the equation and boundary conditions govern only $[0,\pi]$. On the literal longer interval uniqueness fails, since adding $t\max(x-\pi,0)^3$ preserves every specified datum. Also $g$ printed on $[0,\pi)$ must extend continuously to $\pi$ for a continuous solution to exist. For example $g(x)=\sin(1/(\pi-x))$ does not.

On the rod with such a continuous extension, reflect $g$ evenly across zero on $[-\pi,\pi]$ and extend periodically to $w$. Endpoint agreement gives continuity. Define
```math
u(x,t)=\sum_{n\in\mathbb Z}\widehat w(n)e^{-n^2t}e^{inx}\quad(t>0),\qquad u(x,0)=g(x).
```
Bounded coefficients and Gaussian decay justify all differentiations away from time zero. Thus $u_t=u_{xx}$. Even periodic symmetry gives zero spatial derivative at both $0$ and $\pi$. By §4 Exercise 4 convergence at zero is uniform, proving joint continuity. This construction also supplies a periodic extension on the longer interval when desired.

For uniqueness on the rod let $v$ be a real component of a difference of two solutions. On $0\le t\le T$ consider $V=v-\epsilon[(x-\pi/2)^2+3t]$ with $\epsilon>0$. A maximum at positive time cannot be at either end, since $V_x(0,t)=\epsilon\pi>0$ and $V_x(\pi,t)=-\epsilon\pi<0$. At an interior spatial maximum attained at positive time, $V_t\ge0$ looking backward and $V_{xx}\le0$, contradicting $V_t-V_{xx}=-\epsilon$. Thus $V\le0$ by the initial data. Send $\epsilon$ to zero and repeat for $-v$ to conclude equality.
