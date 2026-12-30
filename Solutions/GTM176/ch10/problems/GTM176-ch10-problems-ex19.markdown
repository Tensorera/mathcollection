# GTM176 · Problem 10-19

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

Let $(x,v)\in\mathcal E_P$, $q=E(x,v)=\exp_xv$.

If $v=0$, $dE_{(x,0)}$ is bijective (proof of Theorem 5.25), so $(x,0)$ is not a critical point. Let $v\neq0$, $b\gt 0$ and $\gamma(t)=\exp_x(tv/b)$, $0\le t\le b$: a geodesic segment starting normal to $P$ and ending at $q$; every such nonconstant segment is of this form.

For $\xi\in T_{(x,v)}(NP)$ choose a curve $(x(s),v(s))$ in $NP$ with velocity $\xi$ at $s=0$, and let $\Gamma(s,t)=E(x(s),tv(s)/b)$. This is a variation of $\gamma$ through geodesics starting orthogonally to $P$; let $J_\xi$ be its variation field, a transverse Jacobi field:

```math
J_\xi(0)=x'(0),\qquad D_tJ_\xi(0)=\tfrac1bD_sv(0),\qquad J_\xi(b)=\frac d{ds}\Big|_0E(x(s),v(s))=dE_{(x,v)}(\xi).
```

$J_\xi$ depends linearly on $\xi$: in local coordinates its initial data are linear in $\xi$. $\xi\mapsto J_\xi$ is injective: if $J_\xi=0$, then $x'(0)=0$ and $D_sv(0)=0$, and so $\xi=0$. Both $T_{(x,v)}(NP)$ and the space of transverse Jacobi fields along $\gamma$ have dimension $n$ (Problem 10-14(c)), so $\xi\mapsto J_\xi$ is an isomorphism between them.

So $dE_{(x,v)}$ is not injective (equivalently, $(x,v)$ is a critical point) if and only if there is a nontrivial transverse Jacobi field $J$ along $\gamma$ with $J(b)=0$. Taking all $(x,v)$ with $E(x,v)=q$ we get the claim. $\blacksquare$
