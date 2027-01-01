# 15.3.1 (passage from polynomials to measures)

**Label:** 15.3.1 (passage from polynomials to measures)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L64-L71)

Let $f_N=F_N*\mu$, where $F_N$ denotes the Fejér kernel. These polynomials are $E$-spectral. The polynomial estimates give $\|f_N\|_2\leq\sqrt2B\|f_N\|_1\leq\sqrt2B\|\mu\|$. By weak compactness in $L^2$, a subsequence converges weakly to $h\in L^2$. For every continuous test function $v$, Fejér approximation gives $\int vf_N\,dm\to\int v\,d\mu$, while the weakly convergent subsequence gives $\int vh\,dm$ as the same limit. Uniqueness of measures proves $\mu=h\,dm$.

Now $f_N\to h$ in $L^1$. For differences the polynomial inequalities imply $\|f_N-f_M\|_2\leq\sqrt2B\|f_N-f_M\|_1$ and for $p>2$, $\|f_N-f_M\|_p\leq B\sqrt p\|f_N-f_M\|_2$. Thus the sequence is Cauchy in every finite $L^p$ with $p\geq1$, using monotonicity below two. Its limits agree with $h$ by uniqueness of limits in measure. Passing to limits in the inequalities proves both asserted norm bounds. The remaining $0<p<1$ follow from finite measure and $L^1$ membership.
