# §5.2 (4) — Affine transformations of connected compact abelian groups

**Label:** §5.2 (4) — Affine transformations of connected compact abelian groups

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s02-minimality.tex#L86-L94)

Use additive notation and put $B=A-I$. On $G/BG$ the affine map is translation by the image of $a$. The image of a dense orbit under a continuous surjective factor map is dense. Thus minimality implies $[a,BG]=G$ by Theorem 5.4.

Here is the sufficiency of both displayed conditions. For a nonzero character $\chi$ written additively with values in $\mathbb R/\mathbb Z$, the compact subgroups $B^nG$ decrease to zero. They eventually lie in the inverse image of an arc about zero containing no nontrivial subgroup, by compactness. Thus $\chi B^r=0$ for some least $r\ge1$. The nonzero character $\psi=\chi B^{r-1}$ vanishes on $BG$. By the generation hypothesis $\psi(a)$ generates a dense subgroup of $\psi(G)$, which is the entire circle by connectedness. Therefore $\psi(a)$ is irrational modulo one.

For $n\ge0$, expanding $(I+B)^n$ and summing the translation terms gives

$\chi(T^nx)=\sum_{j=0}^{r-1}\binom nj\chi(B^jx)+\sum_{j=0}^{r-1}\binom n{j+1}\chi(B^ja)$.

Its real polynomial lift has irrational leading coefficient $\psi(a)/r!$ modulo the choice of lifts. Weyl's polynomial equidistribution theorem makes the mean of the corresponding exponential zero. Character approximation then gives Haar equidistribution of every orbit and hence minimality.

The remaining necessity, that minimality forces $\bigcap_n B^nG=\{0\}$ for every connected compact metric abelian group, is the unresolved step here. The source attributes the full criterion to Hoare and Parry.
