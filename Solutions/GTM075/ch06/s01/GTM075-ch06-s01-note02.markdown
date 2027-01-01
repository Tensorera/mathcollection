# VI. Notes 2.

**Label:** VI. Notes 2.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch06-s01-notes.tex#L10-L22)

Over the integers write $p\pi(X,Y)=(X+Y)^p-X^p-Y^p$. Expanding the two associations of three summands gives $\pi(X,Y)+\pi(X+Y,Z)=\pi(Y,Z)+\pi(X,Y+Z)$, an integral polynomial identity that survives reduction modulo $p$. This proves associativity. Symmetry gives commutativity, the identity is $(0,0)$, and the inverse is $(-a,-b+\pi(a,-a))$. All these maps are polynomial.

The span of $1,u,\ldots,u^{p-1},v$ is translation stable. In the indicated order translations send every basis entry to itself plus a combination of earlier entries, by the binomial theorem and the defining law. The action is faithful since the coordinates separate points. Its coefficients generate the coordinate algebra by evaluation at the identity, so this gives a unipotent algebraic realization.

Compute repeated addition first with integral polynomial coefficients. Telescoping gives $n(a,b)=(na,nb-((na)^p-na^p)/p)$. At $n=p$ the second coordinate becomes $pb-(p^{p-1}-1)a^p$, which reduces to $a^p$. Thus $(1,0)$ has order $p^2$, excluding a vector group. For infinite $F$ the coordinate functions are algebraically independent, so the variety is irreducible of dimension two. For finite $F$, $F[u,v]$ means the generated function algebra, with the usual finite-field relations.
