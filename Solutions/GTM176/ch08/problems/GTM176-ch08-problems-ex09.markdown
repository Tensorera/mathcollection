# GTM176 · Problem 8-9

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** on the left side $dV_g$ should be the volume form $dV_{\mathring g}$ of the round sphere $\mathbb S^n$; $M$ is oriented by $N$ as in Proposition 2.43, and $\mathbb S^n$ by its outward normal

For $p\in M$, $T_{\nu(p)}\mathbb S^n=\nu(p)^\perp=N_p^\perp=T_pM$ as subspaces of $\mathbb R^{n+1}$. For $v\in T_pM$, $d\nu_p(v)=\overline\nabla_vN=-s(v)$ by the Weingarten equation.

By (2.17) $dV_g(v_1,\dots,v_n)=\det(N_p,v_1,\dots,v_n)$ on $T_pM$, and $dV_{\mathring g}$ at $\nu(p)$ is given on the same space by the same formula, as the outward normal of the sphere at $\nu(p)$ is $\nu(p)=N_p$. So

```math
(\nu^*dV_{\mathring g})(v_1,\dots,v_n)=dV_g(-sv_1,\dots,-sv_n)=\det(-s)\,dV_g(v_1,\dots,v_n)=(-1)^nK\,dV_g(v_1,\dots,v_n),
```

since $K=\det s$. $\blacksquare$
