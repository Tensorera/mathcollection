# Remark after Examples of Bernoulli Shifts — finite entropy criterion

**Label:** Remark after Examples of Bernoulli Shifts — finite entropy criterion

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s09-bernoulli-automorphisms-and-kolmogorov-automorphisms.tex#L16) · [Countable generator formula](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L92-L108)

Let $T$ be the two-sided Bernoulli shift with state probability space $(Y,\mathcal F,\mu)$. Every finite state partition $\alpha$ gives a coordinate-zero partition of the shift whose successive observations are independent with law $\alpha$. Its entropy rate is $H(\alpha)$, hence $h(T)\ge\sup_\alpha H(\alpha)$.

Assume $h(T)<\infty$. Distinct positive-measure atoms of the state measure algebra are disjoint modulo zero, and there are at most countably many since the total mass is one. Choose disjoint representatives $A_i$ by removing preceding overlaps. Their union has full measure. Otherwise its complement $R$ of mass $c>0$ would be nonatomic by construction. The nonatomic measure splitting theorem gives, for every $n$, a partition of $R$ into $n$ sets of mass $c/n$. Together with $Y\setminus R$ this yields state entropy at least $c\log(n/c)$, contradicting the uniform bound by $h(T)$.

The atoms now give a countable partition $\eta$ modulo zero, with any null remainder absorbed into one cell. Every state event agrees modulo zero with a union of these atoms, since on each atom its intersection has either zero or full mass. Thus $\mathcal A(\eta)=\mathcal F$ modulo zero. Truncating to the first $r$ atoms and one remainder yields finite partitions with entropies at most $h(T)$. Their entropies tend to $H(\eta)=\sum_i-\mu(A_i)\log\mu(A_i)$, because the entropy term of the remainder tends to zero. Therefore $H(\eta)<\infty$.

Conversely, suppose a countable finite-entropy state partition $\eta$ generates $\mathcal F$ modulo zero. Its coordinate-zero lift $\xi$ generates the product sigma-algebra modulo zero under integer shifts. Indeed each coordinate state event has a representative in the corresponding translated partition algebra, and such coordinate events generate the product. The countable generator theorem applied to $\xi$ gives $h(T)=h(T,\xi)$. Independence of successive observations gives $H(\bigvee_{j=0}^{n-1}T^{-j}\xi)=nH(\eta)$ by the product probability formula and nonnegative summation. It follows that $h(T)=H(\eta)<\infty$.

Thus in the finite-entropy case the notation $H(\mathcal F)$ on line 16 denotes the entropy of its countable atom partition, equivalently the supremum of the entropies of its finite state partitions.
