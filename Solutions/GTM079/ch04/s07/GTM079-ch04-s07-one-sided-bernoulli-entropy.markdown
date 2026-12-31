# §4.7 (7)

**Label:** §4.7 (7)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s07-examples.tex#L108) · [Theorem 4.18](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L72)

The coordinate-zero partition $\xi$ of the one-sided shift is a one-sided generator: $T^{-j}\xi$ records coordinate $j$ for every $j\ge0$, and these coordinate tests generate the product sigma-algebra. Theorem 4.18 therefore gives $h(T)=h(T,\xi)$ without requiring invertibility.

The length-$n$ join records $n$ independent variables with common distribution $p$. By independence the joint probabilities are products of the single-coordinate probabilities. Expanding the logarithm of each positive product and summing gives block entropy $nH(p)=-n\sum_i p_i\log p_i$. Zero-mass words contribute zero. Normalizing and taking the limit gives $h(T)=-\sum_i p_i\log p_i$.
