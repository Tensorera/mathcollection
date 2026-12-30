# GTM176 · Problem 2-30

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Let $\lbrace M_\alpha\rbrace$ be the components of $M$ and $d_\alpha$ the Riemannian distance on $M_\alpha$. Choose a point $p_\alpha\in M_\alpha$ in each. Define

```math
d(x,y)=\begin{cases}d_\alpha(x,y),&x,y\in M_\alpha,\\d_\alpha(x,p_\alpha)+1+d_\beta(p_\beta,y),&x\in M_\alpha,\ y\in M_\beta,\ \alpha\ne\beta.\end{cases}
```

It is symmetric, nonnegative and zero only for $x=y$. *Triangle inequality* $d(x,z)\le d(x,y)+d(y,z)$: if all three points are in one component, clear. If $x,z\in M_\alpha$, $y\in M_\beta$: $d(x,z)\le d_\alpha(x,p_\alpha)+d_\alpha(p_\alpha,z)\le d(x,y)+d(y,z)$. If $x,y\in M_\alpha$, $z\in M_\beta$: $d(x,z)=d_\alpha(x,p_\alpha)+1+d_\beta(p_\beta,z)\le d_\alpha(x,y)+d_\alpha(y,p_\alpha)+1+d_\beta(p_\beta,z)$; the case $y,z\in M_\beta$ is symmetric. If the components are all different, $d(x,z)=d_\alpha(x,p_\alpha)+1+d_\gamma(p_\gamma,z)\le d(x,y)+d(y,z)$.

*Topology.* For $x\in M_\alpha$ and $r\le1$ the ball $\lbrace y:d(x,y)\lt r\rbrace$ is contained in $M_\alpha$ and is the $d_\alpha$-ball of radius $r$. By Theorem 2.55 these balls form a neighborhood basis at $x$ for the topology of $M_\alpha$, which is an open subset of $M$. So $d$ induces the given topology. $\blacksquare$
