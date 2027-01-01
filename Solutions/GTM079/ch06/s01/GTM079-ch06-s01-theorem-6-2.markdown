# Theorem 6.2

**Label:** Theorem 6.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s01-measures-on-metric-spaces.tex#L36-L58)

For a nonempty closed set $C$, put $f_n(x)=\max\{0,1-nd(x,C)\}$. The distance to a closed set is continuous, so each $f_n$ is continuous, bounded by one and nonnegative. Moreover $f_n\downarrow1_C$. Dominated convergence and the assumed equality of integrals give

$m(C)=\lim_n\int f_n\,dm=\lim_n\int f_n\,d\mu=\mu(C)$.

The empty set has zero measure for both. Corollary 6.1.1 expresses the value on any Borel set as the supremum of the values on its closed subsets, proving $m=\mu$. This proof uses only bounded continuous test functions even on a noncompact metric space.

The displayed separating function in line 49 is malformed. For the source's alternative argument, when $C\subset U$ with $C$ nonempty closed and $X\setminus U$ nonempty closed, the correct continuous function is $d(x,X\setminus U)/(d(x,X\setminus U)+d(x,C))$. Its denominator is positive because the two closed sets are disjoint. It equals one on $C$ and zero outside $U$, giving the indicated comparison of integrals.
