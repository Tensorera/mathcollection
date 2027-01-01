# 8.9

**Label:** 8.9

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch08-s05-ex01-exercises.tex#L79)

## Solution

Let $K=\mathbb Q(\zeta_p)$ and $\pi=\zeta_p-1$. By Corollary 8.15 the $(p-3)/2$ units $E_i$ generate the vector space $E^+/(E^+)^p$, whose dimension is $(p-3)/2$ by Dirichlet's theorem. They consequently form a basis. The map from this space to $K^\times/(K^\times)^p$ is injective: a $p$th root of a unit is a unit, and taking the norm to $K^+$ shows the square of any element of the kernel is a $p$th power there. Since $p$ is odd this forces the class to vanish. Kummer theory now gives Galois group $(\mathbb Z/p)^s$ for the indicated independent subset.

By Exercise 8.1 each irregular $E_i$ is congruent to a rational integer $a$ modulo $p$. The difference $E_i-a$ is real, hence its $\pi$-valuation is even and at least $p-1$. To obtain the stronger congruence needed for primary units, use the logarithmic formula in Proposition 8.12 with $N$ large. It gives $v_p(\log_p E_i^{(N)})=v_p(L_p(1,\omega^i))+i/(p-1)>1$. The ratio $E_i/E_i^{(N)}$ is a $p$th power of a real unit, whose logarithm has $\pi$-valuation at least $p+1$ after taking the $p$th power by Exercise 5.15. Thus $v_\pi(\log_p E_i)\ge p+1$.

Choose the Teichmüller representative $b\in\mathbb Z_p^\times$ of the residue of $E_i$. Reality gives $E_i/b\in1+\pi^2\mathcal O$, where logarithm preserves the valuation of the difference from one. Since $b^p=b$ and $\log_p b=0$, we get $E_i\equiv b^p\pmod{\pi^p}$. Approximation replaces $b$ by a rational integer. Thus each $E_i$ is primary and its ideal is the unit ideal, so Exercise 9.3 gives an everywhere unramified extension. A compositum of unramified local extensions is unramified, completing the proof.

## Source note

The concluding class-group interpretation concerns the $p$-primary class group and its elementary quotient. The extension is the maximal elementary abelian unramified $p$-extension when the stated rank result is used. It need not account for unramified extensions of degree prime to $p$.
