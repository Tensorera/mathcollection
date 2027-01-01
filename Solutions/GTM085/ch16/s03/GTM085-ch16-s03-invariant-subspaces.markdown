# 16.3.11 (invariance and approximation by translates)

**Label:** 16.3.11 (invariance and approximation by translates)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L388)

For any $f$, the closed span $V_f$ of its translates is a closed translation-invariant subspace, since every translation is continuous. Thus preservation of all such subspaces implies $Uf\in V_f$. Conversely, if $Uf\in V_f$ for every $f$, any closed invariant subspace containing $f$ contains $V_f$ and hence $Uf$. This proves the equivalence.

For $F=C$ or $L^p$ with $p<\infty$, each $e_n*f$ belongs to $V_f$ by approximating the integral of $e_n(a)T_af$ by finite sums, using norm continuity of translations. If $U$ has symbol $\phi$, then $\sigma_N(Uf)=\sum_{|n|\leq N}(1-|n|/(N+1))\phi(n)(e_n*f)\in V_f$. Fejér convergence in $F$ proves $Uf\in V_f$.

The unrestricted assertion for all spaces satisfying the standing hypotheses is false as printed. Take $F=M$ with variation norm and let $U\nu=m*\nu$, where $m$ is normalized Haar measure. This is an m-operator. The purely atomic measures form a closed translation-invariant subspace, since a variation limit of a sequence of such measures is supported on the countable union of their supports. Yet $U\delta_0=m$ is nonatomic. Equivalently, no finite linear combinations of translates of $\delta_0$ approximate $m$ in variation. The general claim requires additional hypotheses or a different topology.
