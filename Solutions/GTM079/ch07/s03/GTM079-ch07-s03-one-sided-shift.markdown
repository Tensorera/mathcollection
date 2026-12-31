# §7.3 — Entropy of the one-sided shift

**Label:** §7.3 — Entropy of the one-sided shift

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-calculation-of-topological-entropy.tex#L54)

For the one-sided full shift use the coordinate-zero clopen partition $\alpha$. Its $n$-time join has exactly $k^n$ nonempty disjoint word cylinders, giving $h(T,\alpha)=\log k$. This is a lower bound for the total entropy.

For any open cover $\beta$, compactness and the product topology give a common length $L$ such that the initial $L$-word cylinders refine $\beta$. Indeed the diameters of these cylinders tend uniformly to zero in the usual summable-weight product metric, so a Lebesgue number suffices. The $n$-time join of the length-$L$ cylinder cover consists of at most $k^{n+L-1}$ cylinders. Consequently $h(T,\beta)\le\lim_n(n+L-1)\log k/n=\log k$. Taking the supremum proves $h(T)=\log k$ without requiring an inverse shift.
