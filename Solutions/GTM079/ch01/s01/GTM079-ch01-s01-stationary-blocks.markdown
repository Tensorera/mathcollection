# §1.1 Examples (8)

**Label:** §1.1 Examples (8)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s03-examples-of-measure-preserving-transformations.tex#L28-L44)

**Source defect.** Conditions (i)–(iii) impose only right marginal consistency. On $Y=\{0,1\}$ put mass one on the word consisting of $0$ followed by $n$ copies of $1$ at length $n+1$, and zero on every other word. All three conditions hold. The proposed law gives $m(x_1=0)=1$ from its one-letter prescription and $m(x_0=0,x_1=1)=1$ from its two-letter prescription. These events are disjoint. The stated extension is therefore impossible in general.

For a stationary prescription one also needs $\sum_{b\in Y}p_{n+1}(b,a_0,\ldots,a_n)=p_n(a_0,\ldots,a_n)$. Under this additional condition, assign the indicated law to each consecutive interval. Each law has total mass one by iterating (iii) down to (ii), and (i) gives positivity. Repeated summation at the two ends gives consistency for nested intervals. Marginalizing over missing coordinates gives consistent laws for all finite sets, independent of the chosen containing interval. The Kolmogorov extension theorem applies because the state space is finite. Translation of an interval leaves its law unchanged, hence the shift preserves the resulting measure by uniqueness on cylinders. Conversely every shift-invariant probability gives such laws by taking consecutive-coordinate distributions, and both marginal identities follow by partitioning a cylinder according to the extra symbol.

For Bernoulli laws both identities follow from $\sum p_i=1$. For Markov laws $p_{a_0}\prod_{j=0}^{n-1}P_{a_j a_{j+1}}$, the right identity follows from the row sums and the left from $pP=p$. A zero-weight state occurs with probability zero at any fixed coordinate, hence almost surely nowhere by countable subadditivity. Indeed $p_i=0$ implies $p_jP_{ji}=0$ for every $j$ by stationarity, so restricting to the positive support leaves stochastic rows and preserves stationarity, even if only one state remains. Choosing $P_{ij}=p_j$ recovers the Bernoulli law.

For the one-sided construction use $Y^{\mathbb N_0}$, the same initial-word laws, and $T(x)_i=x_{i+1}$. Under (i)–(iii) the initial intervals are nested and exhaust the coordinates, so the same extension argument gives a unique probability. The preimage of an initial cylinder is the disjoint union of the initial cylinders obtained by prepending one symbol. Left consistency is precisely the condition for its shift invariance. Both hold for the stationary Markov and Bernoulli examples. The original unrestricted claim remains false.
