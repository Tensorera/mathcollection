# Section 10.2, Theorem 10.11(b) polynomial level sets

**Label:** Section 10.2, Theorem 10.11(b) polynomial level sets

**Status:** Solved

[Proof requested](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch10-s02-sobolev-spaces-and-differential-operators-on-l-2-r-m-l2-m-with-constant.tex#L221)

Every nonzero polynomial on $\mathbb R^m$ has a Lebesgue-null zero set, even with complex coefficients. For one variable this follows from finiteness of the root set. Inductively, write a nonzero polynomial as $Q(x',t)=\sum_{j=0}^d a_j(x')t^j$ and choose a coefficient $a_k$ which is not identically zero. Outside the null set where $a_k=0$, the polynomial in $t$ is nonzero and has finitely many zeros. Fubini on each bounded box gives measure zero for its zero set there. Countably many boxes cover the space.

Apply this to $Q=P-s$, which is nonzero because $P$ has positive degree. An eigenfunction of $M_P$ at $s$ would have to vanish outside this null set, hence would be zero in $L^2$. Unitary equivalence gives the same conclusion for $F^{-1}M_PF$.
