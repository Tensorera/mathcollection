# Theorem 5.9

**Label:** Theorem 5.9

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s04-topological-transitivity.tex#L42-L70)

Pointwise, $E\subset T^{-1}E$ means $x\in E$ implies $Tx\in E$, equivalently $TE\subset E$. Taking complements gives the open-set version of (ii).

(i) implies (ii). Let $x$ have dense forward orbit $D$. Every tail $T^pD$ is dense, since continuity gives $X=T^pX=T^p\overline D\subset\overline{T^pD}$ by surjectivity. If a closed forward-invariant $E$ has interior, the orbit enters it at some time $p$. Then $E$ contains the dense tail and equals $X$.

(ii) implies (iii). For nonempty open $U$, the open set $W=\bigcup_{n\ge1}T^{-n}U$ is nonempty by surjectivity and satisfies $T^{-1}W\subset W$. It is dense by (ii), hence meets $V$.

(iii) implies (iv). For a countable nonempty open base $\{U_j\}$ the dense-forward-orbit set is $\bigcap_j\bigcup_{n\ge0}T^{-n}U_j$. Each inner union is open and dense by (iii). Baire's theorem proves the assertion.

(iv) implies (i) by choosing any point of this dense subset of the nonempty space.
