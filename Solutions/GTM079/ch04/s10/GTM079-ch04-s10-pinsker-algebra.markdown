# §4.10 — The Pinsker σ-algebra

**Label:** §4.10 — The Pinsker σ-algebra

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s10-the-pinsker-sigma-algebra-of-a-measure-preserving-transformation.tex#L4-L12)

Work modulo null sets. Write $P=\mathcal P(T)$. A finite join of zero-rate partitions has zero rate by subadditivity. Every set in $P$ can be approximated in measure by sets in these finite joins, since the approximable sets form a sigma-algebra. Thus a finite partition $\alpha$ in $P$ can be approximated by partitions $\beta$ in finite joins, with the same number of labels and error probability $e$ arbitrarily small (approximate its atoms and resolve overlaps in order). For $r$ labels, $H(\alpha\mid\beta)\le H_2(e)+e\log r$, by first recording whether the labels agree. Hence $h(T,\alpha)\le h(T,\beta)+H(\alpha\mid\beta)=o(1)$. The converse follows from the definition of $P$.

Pullback preserves partition rates, giving $T^{-1}P\subset P$. For each zero-rate $\alpha$, the future formula gives $H(\alpha\mid\bigvee_{j\ge1}T^{-j}\alpha)=0$, so $\alpha\subset T^{-1}P$. This proves equality. The finite-partition criterion proves maximality among zero-entropy invariant algebras and gives $P=\mathcal B$ exactly when $h(T)=0$.

For an automorphism the criterion identifies triviality of $P$ with completely positive entropy, hence with the K property by Theorem 4.34. Line 12 omits invertibility for the last equivalence. The fair one-sided binary shift has trivial tail by independence, hence trivial $P$ by pullback invariance, yet its first symbol cannot be recovered from its image. It is not an automorphism. Literal equality of algebras also requires the usual completion convention.
