# Chapter VI, §2, (2.7*) Excision

**Label:** Chapter VI, §2, (2.7*) Excision

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch06-s02-homology-with-local-coefficients.tex#L285)

**Status:** Solved

Call a simplex small if its image lies in $X_1$ or $X_2$. The ordinary small-simplex chain homotopy equivalence for the open cover by their interiors works with local systems in the following explicit sense. On each parameter simplex trivialize the pulled-back system by paths from its leading vertex. Barycentric subdivision and its prism homotopy then use the ordinary integral incidence formulas, with the value at a new vertex transported along the corresponding path. Each such operator can also be applied to cochains by evaluating on its finite chain of simplices and transporting back. The face identities persist because the relevant paths inside a simplex are homotopic.

For clarity, a small-chain retraction can be built inductively, avoiding any requirement of a common subdivision depth for all simplices. Suppose a chain retraction $r$ and homotopy $D$ with $1-r=\partial D+D\partial$ have been constructed on lower degrees, with $r=1,D=0$ on small simplices. For a new simplex $u$ set $z=u-D\partial u$, so $\partial z=r\partial u$ is small. Choose sufficiently many subdivisions $S^N$ to make $S^Nz$ small, and let $T$ satisfy $1-S^N=\partial T+T\partial$ by summing subdivision homotopies. Define $r(u)=S^Nz+T\partial z$ and $D(u)=Tz$. Then $r(u)$ is small since $T$ preserves small chains, $\partial r(u)=r\partial u$, and $u-r(u)=D\partial u+\partial D(u)$. For small $u$ take $N=0$. All formulas take place over the original simplex by the face constructions, so they induce the cochain operators just described. They preserve subspaces. This proves a cochain homotopy equivalence by restriction to small simplices, also relatively, with the degree signs adjusted as in (2.6*).

A small cochain vanishing on $X_2$ is exactly a cochain on $X_1$ vanishing on $X_1\cap X_2$, by extension by zero on the other small simplices. The identification respects coboundaries. The asserted restriction is therefore an isomorphism.
