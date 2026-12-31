# §1.7 Examples (5), Theorem 1.29

**Label:** §1.7 Examples (5), Theorem 1.29

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s08-remarks.tex#L112-L136)

Let $T(x)=aA(x)$ on a compact metric abelian group, with $A$ a continuous surjective endomorphism. Write $B\gamma=\gamma\circ A$ for its action on characters. It is injective by surjectivity of $A$, and $U_T\gamma=\gamma(a)B\gamma$.

If $A$ is ergodic, a nontrivial periodic character would give a nonconstant invariant function by summing its distinct orbit characters. Thus every nontrivial character has an infinite forward orbit without repetitions. For characters $\gamma\ne1$ and $\delta$, $U_T^n\gamma$ is a scalar of modulus one times $B^n\gamma$. Its inner product with $\delta$ consequently vanishes for all sufficiently large $n$. Character density in $L^2$ and the isometry estimate extend this to the strong-mixing correlation limit. Thus (iii) implies (i), and averaging gives (i) implies (ii).

Conversely, suppose $A$ is not ergodic. A nonconstant invariant $L^2$ function has a nonzero coefficient on some nontrivial character $\gamma$. Invariance and injectivity of $B$ make the coefficients equal along its forward orbit, which must be finite by square summability. Hence $B^k\gamma=\gamma$ for some $k>0$. For every multiple $n$ of $k$, $|\langle U_T^n\gamma,\gamma\rangle|=1$, while $\gamma$ has mean zero. The Cesàro mean of these absolute correlations has lower limit at least $1/k$, violating weak mixing. This proves (ii) implies (iii) without requiring connectedness.
