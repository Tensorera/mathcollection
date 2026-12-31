# Theorem 6.17

**Label:** Theorem 6.17

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s05-unique-ergodicity.tex#L14-L22)

Suppose first that $T$ is minimal. For every nonempty open set $U$, the integer translates $T^nU$ cover $X$ by Theorem 5.1. Invariance under the homeomorphism makes every translate have the same measure. If $\mu(U)=0$, their countable union would have measure zero, contradicting $\mu(X)=1$. Thus every invariant probability of a minimal homeomorphism has full support.

Conversely suppose the unique invariant probability $\mu$ has full support. If $T$ were not minimal, Theorem 5.1 would give a nonempty proper closed invariant $K$. The restriction to this compact space has an invariant probability $\nu$ by Corollary 6.9.1. Extend it by $\widehat\nu(B)=\nu(K\cap B)$. The equality $K\cap T^{-1}B=(T|_K)^{-1}(K\cap B)$ proves invariance. But $\widehat\nu(X\setminus K)=0$ while $\mu(X\setminus K)>0$ by full support. This contradicts uniqueness. The conclusion is therefore an equivalence under unique ergodicity, including the direction supplied in the source proof beyond the stated implication.
