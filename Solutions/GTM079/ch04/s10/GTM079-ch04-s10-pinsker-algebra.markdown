# §4.10 — The Pinsker σ-algebra

**Label:** §4.10 — The Pinsker σ-algebra

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s10-the-pinsker-sigma-algebra-of-a-measure-preserving-transformation.tex#L4-L12)

Work modulo null sets. Write $P=\mathcal P(T)$. A finite join of zero-rate partitions has zero rate by subadditivity. Every set in $P$ can be approximated in measure by sets in these finite joins, since the approximable sets form a sigma-algebra. Thus a finite partition $\alpha$ in $P$ can be approximated by partitions $\beta$ in finite joins, with the same number of labels and error probability $e$ arbitrarily small (approximate its atoms and resolve overlaps in order). For $r$ labels, $H(\alpha\mid\beta)\le H_2(e)+e\log r$, by first recording whether the labels agree. Hence $h(T,\alpha)\le h(T,\beta)+H(\alpha\mid\beta)=o(1)$. The converse follows from the definition of $P$.

Pullback preserves partition rates, giving $T^{-1}P\subset P$. For each zero-rate $\alpha$, the future formula gives $H(\alpha\mid\bigvee_{j\ge1}T^{-j}\alpha)=0$, so $\alpha\subset T^{-1}P$. This proves equality. The finite-partition criterion proves maximality among zero-entropy invariant algebras and gives $P=\mathcal B$ exactly when $h(T)=0$.

For an automorphism the criterion identifies triviality of $P$ with completely positive entropy, hence with the K property by Theorem 4.34. Line 12 omits invertibility for the last equivalence. The fair one-sided binary shift has trivial tail by independence, hence trivial $P$ by pullback invariance, yet its first symbol cannot be recovered from its image. It is not an automorphism. Literal equality of algebras also requires the usual completion convention.

Here the finite-algebra assertion reads the isolated $A$ on line 12 as $\mathcal A$ (no separate event is specified). For the approximation above, closure under countable unions follows by truncating to a finite union in measure and summing the finitely many approximation errors. The rate inequality follows by conditioning the length-$n$ name on the entire $\beta$-name and bounding each conditional cost by the single-time cost. For maximality, every event of a zero-entropy restriction belongs to a zero-rate binary partition, hence to $P$.

More explicitly, take the completed fair product on $\{0,1\}^{\mathbb N_0}$, a Lebesgue space. Every event of $P=T^{-n}P$ modulo zero is independent of the first $n$ symbols for each $n$, hence of the generated algebra and itself. The first-symbol event of probability $1/2$ is independent of $T^{-1}\mathcal B$, excluding even invertibility modulo zero. Literal equality $T^{-1}P=P$ also fails here. A singleton is null and belongs to $P$ by its binary partition, whereas every literal preimage is saturated on fibers of size two. Likewise $P=\mathcal N$ here only modulo zero. The K equivalence for invertible maps uses the nontrivial-space convention following Definition 4.13.
