# Theorem 31.12 — A smaller weakly inaccessible cardinal that is not a power of two

**Label:** Theorem 31.12

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L174)

**Status:** Solved

Let $m$ be uncountable weakly compact. It is a regular limit cardinal by 31.11 and is not a power of two by 31.10. Suppose no smaller uncountable cardinal has both these properties. Require a well-order with a last point and the existence of every position $\alpha<m$. For each point $x$ require that it be zero, a successor, $\omega$, or have a selected certificate of one of the following kinds.

1. A cofinal map into $x$ from some ordinal $d<x$.
2. A bound $d<x$ such that for every $y<x$ there is an injection of $y$ into $d$.
3. A bound $d<x$ and a bijection of $x$ with $\mathcal P(d)$.

The first two are expressed by predicates for graphs indexed by the relevant parameters, with functionality, injectivity where needed, and the indicated bounds. For the third use a binary section relation indexed by $x$, with a distinguished bound $d$ supplied by a functional predicate. Require sections indexed by $u<x$ to lie in $d$ and be pairwise distinct. For every $\lambda<m$ add a sentence asserting, whenever this certificate is selected, that every tuple $(z_i)_{i<\lambda}$ of elements below $d$ has its range represented by some section. Explicitly the section condition is $\forall z(H(x,u,z)\leftrightarrow\bigvee_{i<\lambda}z=z_i)$. Include $\lambda=0$ for the empty section. There are $m$ sentences, all in $L_{mm}$.

For a fragment of size $<m$ take an ordinal $\beta+1$ below $m$ containing all requested positions, possible by regularity. At a nonzero limit $x\ne\omega$ use the first certificate if $\operatorname{cf}(x)<x$. The remaining points are uncountable regular cardinals. At a successor cardinal $x=p^+$ use $d=p$ and choose injections of every $y<x$ into $p$. At a regular limit cardinal use the assumed equality $x=2^p$ for some $p<x$, and choose an actual bijection of $x$ with $\mathcal P(p)$. These interpretations satisfy even the full certificate requirements at these points.

A model of the entire theory contains the position $m$. Regularity excludes certificate 1. For any $d<m$, the cardinal $|d|^+<m$ cannot inject into $d$, excluding certificate 2. For certificate 3 every subset of $d$ has an enumeration of length $<m$, so the schemes give genuine surjectivity and hence $m=2^{|d|}$, impossible. This contradicts weak compactness. The guarded formulation repairs the source’s unguarded conditions at zero and the inconsistent indices in its subset enumeration.
