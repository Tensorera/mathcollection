# GTM176 · Problem 12-7

- **Statement:** [ch12-s07-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s07-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** the triangle is nondegenerate: its vertices do not lie on one geodesic

**A distance estimate.** Let $M$ be Cartan–Hadamard and $C\in M$. $\exp_C:T_CM\to M$ is a diffeomorphism. *For $x\in T_CM$, $x\neq0$, and $\xi\in T_x(T_CM)\cong T_CM$: $|d(\exp_C)_ x\xi|\ge|\xi|$.* Decompose $\xi=\xi^\top+\xi^\perp$ into a multiple of $x$ and a vector orthogonal to $x$; by the Gauss lemma the images are orthogonal, and $|d(\exp_C)_ x\xi^\top|=|\xi^\top|$. Let $l=|x|$, $J$ the Jacobi field along $\gamma(t)=\exp_C(tx/l)$ with $J(0)=0$, $D_tJ(0)=\xi^\perp/l$; $J(l)=d(\exp_C)_ x\xi^\perp$. Where $J\neq0$, $\phi=|J|$ satisfies

```math
\phi''=\frac{|D_tJ|^2-\phi'^2}\phi-\frac{Rm(J,\gamma',\gamma',J)}\phi\ge0,
```

because $\phi'=\langle D_tJ,J\rangle/|J|\le|D_tJ|$. $\phi(0)=0$, $\phi'(0^+)=|\xi^\perp|/l$. So $\phi(l)\ge|\xi^\perp|$. If all sectional curvatures are negative, $\phi''\gt 0$ and $\phi(l)\gt |\xi^\perp|$ if $\xi^\perp\neq0$.

So for $A=\exp_C\widetilde A$, $B=\exp_C\widetilde B$ and the geodesic segment $\sigma=\exp_C\circ\widetilde\sigma$ from $A$ to $B$, $d_g(A,B)=L_g(\sigma)\ge L(\widetilde\sigma)\ge|\widetilde A-\widetilde B|$. In the strictly negative case the first inequality is strict if $\sigma$ is not radial from $C$: if $\sigma$ is tangent to a radial geodesic at one point, it is contained in it. So for a nondegenerate triangle it is strict.

**(a)** With $\widetilde A,\widetilde B\in T_CM$: $|\widetilde A|=d_g(C,A)=b$, $|\widetilde B|=a$, and the angle between them is $\angle C$. So by the Euclidean law of cosines $c^2\ge|\widetilde A-\widetilde B|^2=a^2+b^2-2ab\cos\angle C$, with strict inequality if the curvature is strictly negative.

**(b)** $a,b,c$ satisfy the triangle inequalities, so there is a Euclidean triangle (possibly degenerate) with sides $a,b,c$. Let $\alpha,\beta,\gamma$ be its angles opposite $a,b,c$. $\cos\gamma=\frac{a^2+b^2-c^2}{2ab}\le\cos\angle C$ by (a), so $\angle C\le\gamma$. In the same way $\angle A\le\alpha$, $\angle B\le\beta$. The sum is $\le\alpha+\beta+\gamma=\pi$, strictly in the strictly negative case. $\blacksquare$
