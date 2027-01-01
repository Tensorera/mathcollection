# The integers as a free group on one generator

**Label:** The integers as a free group on one generator

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ss07-categories-products-coproducts-and-free-objects.tex#L105-L111)

Let $X=\{1\}$ and let $i:X\to\mathbf Z$ be inclusion. Given a set map $f:X\to G$, put $g=f(1)$ and define $F:\mathbf Z\to G$ by $F(n)=g^n$. The power law gives $F(m+n)=g^{m+n}=g^mg^n=F(m)F(n)$ for all integers, so $F$ is a homomorphism. Also $Fi=f$.

Every homomorphism $T:\mathbf Z\to G$ satisfies $T(n)=T(1)^n$ by preservation of integer powers in additive notation. If $Ti=f$, this equals $g^n$, so $T=F$. Existence and uniqueness establish the free-object property.
