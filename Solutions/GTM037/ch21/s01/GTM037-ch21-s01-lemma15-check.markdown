# Lemma 21.15 — Counting basic equivalence structures

**Label:** Lemma 21.15

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L151)

**Status:** Solved

For (i), let $c_n$ be the number of equivalence classes of size $n$ for $1\le n\le m$. The defining bounds give $0\le c_n\le m$. Two such structures are isomorphic exactly when these vectors agree, because an isomorphism matches equal-sized classes, and conversely bijections between matched classes combine into an isomorphism. Every vector except the all-zero vector is realized by disjoint sets of the specified sizes. There are therefore $(m+1)^m-1$ isomorphism types.

For (ii), the number of elements is $\sum_{n=1}^m nc_n\le m\sum_{n=1}^m n=m^2(m+1)/2$. Taking exactly $m$ classes of each allowed size realizes equality.
