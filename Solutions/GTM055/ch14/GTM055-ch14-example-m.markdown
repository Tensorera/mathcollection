# Chapter 14 · Example M.

**Label:** Example M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L746-L754)

**Status:** Solved

Write $q(f)=\int |f|/(1+|f|)\,d\mu$. For a continuous linear functional $\varphi$, choose $\delta>0$ such that $q(h)<\delta$ implies $|\varphi(h)|<1$. Partition the interval, up to a null set, into $N$ intervals $I_k$ of equal length with $1/N<\delta$. For arbitrary $f$ put $h_k=Nf\chi_{I_k}$. The integrand defining $q$ is bounded by one, so $q(h_k)\leq1/N$. Since $f=N^{-1}\sum_kh_k$ almost everywhere, $|\varphi(f)|<1$ for every $f$. Applying the same bound to all scalar multiples gives $\varphi(f)=0$.

For the convex-set assertion choose $a\in C^\circ$ and $\delta>0$ with $a+\{q<\delta\}\subset C$. Given any $f$, apply the preceding partition construction to $f-a$. Then every $a+N(f-a)\chi_{I_k}$ belongs to $C$, and their average is $f$ almost everywhere. Convexity gives $f\in C$. In fact such a convex set equals the whole space, which implies the stated density.
