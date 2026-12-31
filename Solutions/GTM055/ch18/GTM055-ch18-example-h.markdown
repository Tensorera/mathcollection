# Chapter 18 · Example H.

**Label:** Example H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L698-L720)

**Status:** Solved

For each component $G$ of $K^\circ$, its boundary lies in $\partial K$. Indeed an interior boundary point would have a connected disk in $K^\circ$ meeting $G$ and hence contained in $G$. The maximum modulus principle gives $\sup_G|f|\le\sup_{\partial K}|f|$ for $f\in A(K)$. Together with the boundary values this proves $\|f\|_K=\|f|_{\partial K}\|$. Restriction is therefore an isometric algebra embedding with closed image. Transport a bounded functional to that image, extend it without increasing its norm by Hahn–Banach, and apply Theorem 18.3 on $\partial K$. This yields a representing complex Borel measure of variation norm equal to the functional norm. For $P(K)$ first use the isometric extension to $P(\widehat K)$ from Proposition 18.13 and then the same maximum principle on $\widehat K$. Its boundary is the outer boundary of $K$, giving the stated refinement.

On the closed unit disk, evaluation at $a$ has norm one by the constant one test. For $|a|=1$ the point mass $\delta_a$ represents it. For $|a|<1$, apply Cauchy's formula to $f_s(z)=f(sz)$ with $s<1$, analytic beyond the closed unit disk, then let $s\uparrow1$. Uniform convergence gives

$$f(a)=\frac1{2\pi i}\int_Z\frac{f(z)}{z-a}\,dz=\frac1{2\pi}\int_0^{2\pi} f(e^{it})\frac{e^{it}}{e^{it}-a}\,dt.$$

This supplies an explicit representing measure. At $a=0$ its density is constant $1/(2\pi)$ relative to arc length, proving the final assertion without assuming analyticity beyond the boundary for $f$ itself.
