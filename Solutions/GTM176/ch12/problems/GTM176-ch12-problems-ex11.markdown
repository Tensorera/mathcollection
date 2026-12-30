# GTM176 · Problem 12-11

- **Statement:** [ch12-s07-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s07-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $D=\max(d_1,\dots,d_N)$ (misprint $d_n$)

$\Gamma$ acts on $\widetilde M$ by isometries, freely, as a group of covering automorphisms.

**(a)** Let $W$ be an evenly covered neighborhood of $\pi(p)$ and $W_0$ the sheet over $W$ containing $p$. If $\psi\in\Gamma$, $\psi\ne\mathrm{Id}$, then $\psi(p)\in\pi^{-1}(\pi(p))$ is different from $p$, so $\psi(p)\notin W_0$. Choose $\varepsilon\gt 0$ with $B_{2\varepsilon}(p)\subseteq W_0$; $d(p,\psi(p))\ge2\varepsilon$ for all $\psi\neq\mathrm{Id}$ in $\Gamma$. For $\psi_1\neq\psi_2$, $d(\psi_1(p),\psi_2(p))=d(p,\psi_1^{-1}\psi_2(p))\ge2\varepsilon$, so the balls of radius $\varepsilon$ are disjoint.

**(b)** Let $\psi=\sigma_1\cdots\sigma_m$ with $\sigma_i\in S\cup S^{-1}$. $d(p,\varphi_i^{-1}(p))=d(\varphi_i(p),p)=d_i\le D$. By the triangle inequality

```math
d(p,\psi(p))\le\sum_{j=1}^md(\sigma_1\cdots\sigma_{j-1}(p),\sigma_1\cdots\sigma_j(p))=\sum_{j=1}^md(p,\sigma_j(p))\le mD .
```

So $B_\varepsilon(\psi(p))\subseteq B_{mD+\varepsilon}(p)$.

**(c)** Let $N(m)$ be the number of elements of $\Gamma$ of length at most $m$ (with the identity). $\widetilde M$ is complete with nonnegative Ricci curvature. The balls $B_\varepsilon(\psi(p))=\psi(B_\varepsilon(p))$ for these $\psi$ are disjoint, have the same volume $V_\varepsilon\gt 0$, and lie in $B_{mD+\varepsilon}(p)$. By the Bishop–Gromov theorem with $c=0$ and Problem 10-5

```math
N(m)V_\varepsilon\le\mathop{\mathrm{Vol}}(B_{mD+\varepsilon}(p))\le\tfrac1n\alpha_{n-1}(mD+\varepsilon)^n\le\tfrac1n\alpha_{n-1}(D+\varepsilon)^nm^n\qquad(m\ge1).
```

So $N(m)\le Cm^n$, and $\Gamma$ has polynomial growth of order at most $n$. $\blacksquare$
