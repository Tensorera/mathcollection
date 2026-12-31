# GTM036 · 6N

- **Statement:** [ch02-ex03-problems.tex · 6N](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch02-ex03-problems.tex)
- **Status:** Solved

Power subadditivity $(a+b)^p\le a^p+b^p$ for nonnegative arguments follows by concavity applied to each fraction of the total. Thus the power integral satisfies 6C by scaling, giving the indicated invariant pseudometric and cofinal closed balls. Triangle inequality for the root fails on two disjoint normalized indicators since $2^{1/p}>2$, though it can hold on a single atom.

(a) Every ball is bounded by homogeneity of the root.

(b) If finite measure values are bounded, choose finite-measure sets approaching their supremum. Their union $D$ has this supremum by continuity from below on finite unions. Every finite-measure set lies there modulo null sets by maximality. If values are finite in number, splitting $D$ into positive pieces terminates at atoms since there is a least positive value (zero supremum is trivial). Every integrable-power function vanishes off $D$ almost everywhere by its positive thresholds and is constant almost everywhere on each atom by testing rational cuts of real and imaginary parts. Thus the topology is pulled back from finitely many scalar coordinates since the root is comparable to their maximum by positive atom weights.

With infinitely many values, unbounded finite measures give successive disjoint positive finite pieces by removing previous pieces from larger sets. In the bounded case $D$ cannot be a finite union of atoms modulo null sets. Split it into positive pieces, retain a side still lacking finite atomic decomposition and set the other aside, repeating indefinitely. On disjoint pieces $A_j$ take $e\mu(A_j)^{-1/p}1_{A_j}$. Their first $n$ averages have root $en^{1/p-1}$ by disjointness. Thus no convex neighborhood fits in the unit ball.

(c) On an atom the integral has modulus at most $\mu(A)^{1-1/p}\|f\|_p$ by essential constancy. Without atoms partition any finite positive set into countably many pieces of measure at most $\delta$ modulo null sets. Take a maximal disjoint family of such positive pieces by Zorn. It is countable by finite measure and any positive remainder admits such a piece by repeatedly taking a smaller positive part of a split. A continuous functional satisfies $\vert\phi(f)\vert\le C\|f\|_p$ by scaling a ball of bounded values. Apply to indicators and sum over the partition (partial unions converge in the root) to bound the value on the original indicator by $C\delta^{1/p-1}$ times its measure. Let $\delta$ decrease to zero. Simple functions supported on finite-measure sets are dense by truncating to $1/n\le\vert f\vert\le n$ and approximating uniformly there, using dominated convergence for truncation. Thus the functional vanishes.

(d) Power subadditivity gives $\|f\|_1\le\|f\|_p$ by finite sums and passage to the limit. Any continuous seminorm is uniformly bounded by some $C$ on unit coordinate vectors by scaling a neighborhood. Hence it is bounded by $C\|f\|_1$ on finite sums and by continuity on all of $\ell^p$ via truncation. Apply 6.6 for maximality. Finite sums are dense in $\ell^1$ by series convergence.
