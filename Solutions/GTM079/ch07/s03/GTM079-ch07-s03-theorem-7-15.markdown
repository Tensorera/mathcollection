# Theorem 7.15

**Label:** Theorem 7.15

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L176-L184)

Put $a=\sup_{x\in M}\|\tau_xT\|$. For finite $a$ the derivative bound gives $d(Tx,Ty)\le a d(x,y)$ in the Riemannian distance. Indeed along any piecewise smooth curve the length of its image is at most $a$ times the original length, by the derivative bound in local coordinates, or by the mean-value inequality along the curve. Take the infimum over joining curves. Thus $T$ is uniformly continuous. If $a\le1$ then $d_n=d$ and the entropy is zero. For $a=0$ the displayed bound is read using $\log0=-\infty$.

Suppose $1<a<\infty$. Every compact $K\subset M$ admits constants $C,r_0>0$ so that it can be covered by at most $Cr^{-p}$ balls of radius $r$ whenever $0<r<r_0$. To see this, cover $K$ by finitely many coordinate neighborhoods whose closures lie in larger charts, taking the smaller coordinate images to be bounded cubes. On each closed cube the Riemannian metric coefficients are bounded above, so lengths of straight coordinate segments bound Riemannian distances by a fixed multiple of Euclidean distance. A Euclidean cubical grid of side proportional to $r$ supplies the stated covering number after summation over the charts.

Inductively $d_n(x,y)\le a^{n-1}d(x,y)$. A cover by ordinary balls of radius $r=\varepsilon a^{-(n-1)}$ therefore spans $K$ in the orbit metric at resolution $\varepsilon$. For large $n$ this gives $r_n(\varepsilon,K)\le C\varepsilon^{-p}a^{p(n-1)}$. The normalized logarithmic upper limit is at most $p\log a$. Take the resolution limit and then the supremum over compact $K$. The resulting bound is $h_d(T)\le\max(0,p\log a)$.

For infinite $a$ the displayed upper bound is vacuous wherever entropy is defined. On a noncompact domain differentiability alone need not imply uniform continuity, so that case requires either the orbit-count extension of the definition or the section's standing uniform continuity hypothesis. For a compact manifold a $C^1$ derivative has bounded norm, proving the stated finite-entropy consequence.
