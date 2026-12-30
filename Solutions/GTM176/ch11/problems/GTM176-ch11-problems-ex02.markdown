# GTM176 · Problem 11-2

- **Statement:** [ch11-s03-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch11-s03-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $\gamma$ is a unit-speed geodesic, $J$ is a normal Jacobi field, and $t\in(0,b]$: $r$ is not smooth on $P$, and for the transverse field $J=t\gamma'$, $D_tJ=\gamma'$ but $\mathcal H_r(J)=0$

Let $p=\gamma(0)$, $c$ a curve in $P$ with $c'(0)=J(0)$, and, as in the solution of Problem 10-14(b), $\nu(s)$ a normal field along $c$ with $\nu(0)=\gamma'(0)$, $D_s\nu(0)=D_tJ(0)$. $J$ is normal, so $\frac d{ds}|_ 0|\nu(s)|=\langle D_tJ(0),\gamma'(0)\rangle=0$, and replacing $\nu$ by $\nu/|\nu|$ we may assume $|\nu(s)|=1$ without changing $D_s\nu(0)$. Then $\Gamma(s,t)=\exp_{c(s)}(t\nu(s))$ is for small $s$ and $t\in[0,b]$ a variation of $\gamma$ through unit-speed geodesics, with values in $U$, with variation field $J$.

Each $\Gamma_s$ is a geodesic $t\mapsto E(c(s),t\nu(s))$, along which $r=t$, and by the Gauss lemma for submanifolds (Theorem 6.38) $\partial_t\Gamma(s,t)=\partial_r|_ {\Gamma(s,t)}=\mathop{\mathrm{grad}}r$ for $t\in(0,b]$. So

```math
D_tJ(t)=D_t\partial_s\Gamma(0,t)=D_s\partial_t\Gamma(0,t)=D_s(\mathop{\mathrm{grad}}r|_{\Gamma(s,t)})\big|_{s=0}=\nabla_{J(t)}\mathop{\mathrm{grad}}r=\mathcal H_r(J(t)).\qquad\blacksquare
```
