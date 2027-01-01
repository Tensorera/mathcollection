# Chapter 17 · Theorem 17.24.

**Label:** Theorem 17.24.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L1104-L1176)

**Status:** Solved

Work on $U=U_1\cap U_2$, which contains $K=\sigma(x)$. Scalar linear combinations and products are locally analytic there. A common envelope and linearity of integration give $(\alpha f+\beta g)(x)=\alpha f(x)+\beta g(x)$.

Choose an outer envelope $\Gamma$ of $K$ in $U$. Its winding number is one on an open neighborhood $V$ of $K$ disjoint from its trace. Choose an inner envelope $\gamma$ of $K$ in $V$. Then $w_\Gamma=1$ on the trace of $\gamma$ and $w_\gamma=0$ on that of $\Gamma$. Write $R(z)=(z1-x)^{-1}$. The resolvent identity is

$$R(z)R(w)=\frac{R(w)-R(z)}{z-w}.$$

Indeed, multiply the difference $(z1-x)-(w1-x)$ on the left by $R(z)$ and on the right by $R(w)$. Bounded multiplication moves through the two defining integrals, yielding

$$(2\pi i)^2 f(x)g(x)=\int_\gamma\int_\Gamma f(z)g(w)R(z)R(w)\,dw\,dz.$$

The two traces are disjoint compact sets, so their mutual distance is positive. The terms obtained by substituting the resolvent identity are continuous on their product. The iterated integrals can be interchanged, for example by uniformly approximating each integral with tagged sums using uniform continuity and the finite lengths of both chains. The term containing $R(w)$ vanishes because $\int_\gamma f(z)/(z-w)\,dz=2\pi i w_\gamma(w)f(w)=0$. The other term uses $\int_\Gamma g(w)/(w-z)\,dw=2\pi i g(z)$. Thus the double integral equals $2\pi i\int_\gamma f(z)g(z)R(z)\,dz$. Dividing by $(2\pi i)^2$ proves multiplicativity.
