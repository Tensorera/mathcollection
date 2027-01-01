# Chapter 9 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L195-L201) · [Proposition 9.8.](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L603)

**Status:** Solved

For finite measures set $\tau=\mu+\nu$ and take $f=d\nu/d\tau$. Since $0\le\nu\le\tau$, integration over the sets $\{f>1+1/n\}$ shows $f\le1$ almost everywhere. Change it on a null set so $0\le f\le1$ everywhere. Expanding $\nu(E)=\int_E f\,d\tau$ and subtracting the finite integral against $\nu$ yields (9).

On $B=\{f=1\}$ equation (9) gives $\mu(B)=0$. If $E\subset A=\{f<1\}$ is $\mu$-null, then $\int_E(1-f)\,d\nu=0$. Since $1-f$ is strictly positive there, $\nu(E)=0$. Thus $\nu_1(E)=\nu(E\cap A)$ is absolutely continuous and $\nu_2(E)=\nu(E\cap B)$ is singular.

For two sigma-finite measures disjointize a countable common finite-measure cover obtained by intersecting the two exhaustions. Apply the finite construction in each piece and unite its singular sets to obtain one $\mu$-null set $B$. Restriction to $B$ and its complement gives the required global decomposition by countable additivity. For two decompositions unite their singular supporting null sets into $C$. On $C$ both absolutely continuous measures vanish and both singular measures equal the restriction of $\nu$. On its complement the reverse holds. This proves uniqueness without subtracting infinite values.
