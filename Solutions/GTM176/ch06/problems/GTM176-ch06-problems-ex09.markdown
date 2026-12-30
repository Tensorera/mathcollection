# GTM176 · Problem 6-9

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved

**Complete choice.** Let $d$ be the distance function constructed in Problem 2-30; points in different components have distance $\ge1$. Let $(x_i)$ be a Cauchy sequence. For large $i,j$, $d(x_i,x_j)\lt 1$, so all $x_i$ with large $i$ are in one component $M_\alpha$, and there $d=d_\alpha$. $M_\alpha$ is geodesically complete, so by the Hopf–Rinow theorem $(M_\alpha,d_\alpha)$ is complete, and the sequence converges.

**Noncomplete choice.** $M$ has countably many components (second countability); let them be $M_1,M_2,\dots$, infinitely many. Choose $p_n\in M_n$ and define

```math
d(x,y)=\begin{cases}d_n(x,y),&x,y\in M_n,\\d_m(x,p_m)+\big|\tfrac1m-\tfrac1n\big|+d_n(p_n,y),&x\in M_m,\ y\in M_n,\ m\neq n.\end{cases}
```

It is a distance function: the triangle inequality is checked as in Problem 2-30, using the triangle inequality for $|\frac1m-\frac1n|$ on the points $\frac1n$. It restricts to $d_n$ on $M_n$. *Topology:* for $x\in M_n$ and $r\lt \frac1n-\frac1{n+1}$ the ball of radius $r$ around $x$ is contained in $M_n$, since $|\frac1m-\frac1n|\ge\frac1n-\frac1{n+1}$ for $m\ne n$; there it is the $d_n$-ball. So $d$ induces the given topology.

$d(p_m,p_n)=|\frac1m-\frac1n|$, so $(p_n)$ is a Cauchy sequence. It has no limit: for $x\in M_k$ and $n\gt k$, $d(p_n,x)\ge\frac1k-\frac1n\to\frac1k\gt 0$. So $(M,d)$ is not complete. $\blacksquare$
