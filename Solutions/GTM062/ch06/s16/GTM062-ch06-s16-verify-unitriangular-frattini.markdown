# The Frattini subgroup of UT_n(Z).

**Label:** The Frattini subgroup of UT_n(Z).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss02-general-properties.tex#L73)

**Status:** Solved

Let $U=\mathrm{UT}_n(\mathbf Z)$ and let $U_2$ consist of the matrices whose first superdiagonal vanishes. The first-superdiagonal map $U\to\mathbf Z^{n-1}$ is a surjective homomorphism with kernel $U_2$. Thus $U'\le U_2$. Conversely every transvection $I+aE_{ij}$ with $j-i\ge2$ equals $[I+aE_{i,j-1},I+E_{j-1,j}]$. These transvections generate $U_2$ by successive elimination, giving $U'=U_2$.

The strictly upper triangular ring is nilpotent, so $U$ is nilpotent by Exercise 16.1.4. Theorem 16.2.5 gives $U_2=U'\le\Phi(U)$, which is the requested reverse inclusion.

For completeness, if $u\notin U_2$, some first-superdiagonal coordinate is a nonzero integer $a$. Choose a prime $p$ not dividing $a$. Taking that coordinate modulo $p$ gives an epimorphism $U\to C_p$ whose kernel is maximal and excludes $u$. Thus $u\notin\Phi(U)$ and $\Phi(U)=U_2$.
