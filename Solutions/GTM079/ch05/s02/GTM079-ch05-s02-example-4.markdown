# §5.2 (4) — Affine transformations of connected compact abelian groups

**Label:** §5.2 (4) — Affine transformations of connected compact abelian groups

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s02-minimality.tex#L86-L94)

Use additive notation and put $B=A-I$. On $G/BG$ the affine map is translation by the image of $a$. The image of a dense orbit under a continuous surjective factor map is dense. Thus minimality implies $[a,BG]=G$ by Theorem 5.4.

Here is the sufficiency of both displayed conditions. For a nonzero character $\chi$ written additively with values in $\mathbb R/\mathbb Z$, the compact subgroups $B^nG$ decrease to zero. They eventually lie in the inverse image of an arc about zero containing no nontrivial subgroup, by compactness. Thus $\chi B^r=0$ for some least $r\ge1$. The nonzero character $\psi=\chi B^{r-1}$ vanishes on $BG$. By the generation hypothesis $\psi(a)$ generates a dense subgroup of $\psi(G)$, which is the entire circle by connectedness. Therefore $\psi(a)$ is irrational modulo one.

For $n\ge0$, expanding $(I+B)^n$ and summing the translation terms gives

$\chi(T^nx)=\sum_{j=0}^{r-1}\binom nj\chi(B^jx)+\sum_{j=0}^{r-1}\binom n{j+1}\chi(B^ja)$.

Its real polynomial lift has irrational leading coefficient $\psi(a)/r!$ modulo the choice of lifts. Weyl's polynomial equidistribution theorem makes the mean of the corresponding exponential zero. Character approximation then gives Haar equidistribution of every orbit and hence minimality.

For the other necessity, suppose some nonzero $z$ belongs to every $B^nG$. Choose a character $\chi$ with $\chi(z)\ne0$, using separation by characters. Write $D\eta=\eta\circ B$ on the character group. Then $D^n\chi\ne0$ for all $n$. On the cyclic module $M=\mathbb Z[D]\chi$ the ascending chain $\ker(D^j|_M)$ stabilizes, say at $j=s$, since $M$ is a quotient of the Noetherian ring $\mathbb Z[t]$ as a module. Thus $D$ is injective on $N=D^sM\ne0$, since $D^{s+1}u=0$ implies $D^su=0$ for $u\in M$.

Put $H=\bigcap_{\eta\in N}\ker\eta$. This is a proper closed subgroup preserved into itself by $B$ and $A=I+B$. On $Q=G/H$ the induced $\bar B$ is onto. Indeed the characters in $N$ descend to $Q$ and separate its points, so their complex exponentials span a dense subalgebra of $C(Q)$ by Stone–Weierstrass. For every nonzero $\eta\in N$ the corresponding exponential has Haar integral zero both before and after composition with $\bar B$, since $D\eta\ne0$. Hence $\bar B$ preserves Haar probability and its compact image must be all of $Q$ by full support.

Choose $q$ with $\bar Bq=-\bar a$. Then $q$ is fixed by the induced affine map. Its fiber is nonempty, proper, closed and forward invariant, contradicting minimality (every forward orbit of a minimal homeomorphism is dense, since its nonempty compact $\omega$-limit set is invariant). This proves the intersection condition.

Finally, although §5.1(4) initially assumes only surjectivity of $A$, the intersection condition itself forces injectivity. If $Ax=0$ then $Bx=-x$, so $x=B^n((-1)^nx)$ for every $n$ and hence $x=0$. Thus in the sufficiency direction $T$ really is a homeomorphism as required by Definition 5.1.
